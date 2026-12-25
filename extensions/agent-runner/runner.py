#!/usr/bin/env python3
"""
Agent Runner — file-watcher relay for the spec-driven delivery kit.

Watches thread.md for changes, parses the last Next: line, and invokes
the configured agent CLI automatically. No tmux, no Enter, no TUI state.

Usage:
    python3 runner.py --workspace /path/to/workspace --thread workflow/TICKET/thread.md
    python3 runner.py --workspace . --thread workflow/KIT2-010/thread.md --config agents.yml
"""

import argparse
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("Error: PyYAML required. Run: pip install pyyaml")

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
except ImportError:
    sys.exit("Error: watchdog required. Run: pip install watchdog")


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

DEFAULT_CONFIG = {
    "max_turns": 20,
    "context_lines": 100,
}


def load_config(config_path: Path) -> dict:
    if not config_path.exists():
        sys.exit(
            f"Error: agents.yml not found at {config_path}\n"
            f"Copy extensions/agent-runner/agents.yml.example to {config_path} and configure it."
        )
    with open(config_path) as f:
        raw = yaml.safe_load(f) or {}
    config = {**DEFAULT_CONFIG, **raw}
    for role in ("writer", "reviewer"):
        if role not in config:
            sys.exit(f"Error: agents.yml missing '{role}' section.")
        if "command" not in config[role]:
            sys.exit(f"Error: agents.yml '{role}' section missing 'command'.")
    return config


def validate_commands(config: dict):
    import shutil
    for role in ("writer", "reviewer"):
        cmd = config[role]["command"]
        if not shutil.which(cmd):
            sys.exit(
                f"Error: '{cmd}' (configured for {role}) not found on PATH.\n"
                f"Install it or update agents.yml."
            )


# ---------------------------------------------------------------------------
# Thread.md parsing
# ---------------------------------------------------------------------------

NEXT_PATTERN = re.compile(r"^Next:\s*(\w+)", re.MULTILINE)


def parse_next_role(thread_path: Path) -> str | None:
    """Return the role named in the last Next: line, or None if not found."""
    try:
        text = thread_path.read_text()
    except OSError:
        return None
    matches = NEXT_PATTERN.findall(text)
    return matches[-1] if matches else None


def read_context(thread_path: Path, context_lines: int) -> str:
    """Return the last N lines of thread.md as context for the agent."""
    try:
        lines = thread_path.read_text().splitlines()
    except OSError:
        return ""
    return "\n".join(lines[-context_lines:])


# ---------------------------------------------------------------------------
# Agent invocation
# ---------------------------------------------------------------------------

def build_prompt(role: str, context: str, thread_path: Path) -> str:
    return (
        f"You are the {role} in a spec-driven delivery workflow.\n"
        f"Read the recent thread entries below and do your part.\n"
        f"Return ONLY your thread entry as plain text — do not write any files.\n"
        f"The runner will append your response to thread.md automatically.\n"
        f"Format your entry as:\n"
        f"## {role} — YYYY-MM-DD HH:MM\n\n"
        f"<your findings or response>\n\n"
        f"Next: <Role> — <what>\n\n"
        f"--- Recent thread entries ---\n{context}\n--- End of thread entries ---"
    )


def append_to_thread(thread_path: Path, content: str):
    """Append agent response to thread.md using shell append (never edit tool)."""
    timestamp = time.strftime("%Y-%m-%d %H:%M")
    entry = f"\n---\n\n## Agent Runner — {timestamp}\n\n{content.strip()}\n"
    with open(thread_path, "a") as f:
        f.write(entry)


def invoke_agent(role: str, agent_cfg: dict, prompt: str) -> tuple[bool, str]:
    """
    Invoke the agent CLI, streaming output to terminal in real time.
    Returns (success, full_output).
    Command pattern: <command> [args...] "<prompt>"
    """
    cmd = [agent_cfg["command"]] + agent_cfg.get("args", []) + [prompt]
    print(f"\n{'─' * 60}")
    print(f"[{role.upper()}]")
    print(f"{'─' * 60}")
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        lines = []
        for line in proc.stdout:
            print(line, end="", flush=True)
            lines.append(line)
        proc.wait(timeout=300)
        print(f"\n{'─' * 60}\n")
        if proc.returncode != 0:
            error = proc.stderr.read().strip() or "(no output)"
            return False, f"[Runner] {role} CLI exited {proc.returncode}:\n{error}"
        return True, "".join(lines).strip()
    except FileNotFoundError:
        return False, f"[Runner] Command not found: {agent_cfg['command']}"
    except subprocess.TimeoutExpired:
        proc.kill()
        return False, f"[Runner] {role} CLI timed out after 300s."


# ---------------------------------------------------------------------------
# Runner state machine
# ---------------------------------------------------------------------------

class Runner:
    def __init__(self, thread_path: Path, config: dict):
        self.thread_path = thread_path
        self.config = config
        self.turns = 0
        self.consecutive_failures = 0
        self.active = threading.Lock()
        self._stopped = False

    def handle_change(self):
        """Called by watcher on thread.md change. Skips if agent already running."""
        if self._stopped:
            return
        if not self.active.acquire(blocking=False):
            return  # AC-08: mutex — skip if already running
        try:
            self._dispatch()
        finally:
            self.active.release()

    def _dispatch(self):
        role = parse_next_role(self.thread_path)
        if role is None:
            return

        role_lower = role.lower()

        if role_lower == "user":
            print(f"[Runner] Waiting for user. Next: User.")
            self._stopped = True
            return

        if role_lower not in ("writer", "reviewer"):
            return  # ignore Next: Reviewer (round 2 etc) variants — only exact match

        if self.turns >= self.config["max_turns"]:
            print(f"[Runner] Max turns ({self.config['max_turns']}) reached. Stopping.")
            self._stopped = True
            return

        agent_cfg = self.config.get(role_lower)
        if not agent_cfg:
            print(f"[Runner] No config for role '{role_lower}'. Stopping.")
            self._stopped = True
            return

        self.turns += 1
        context = read_context(self.thread_path, self.config["context_lines"])
        prompt = build_prompt(role, context, self.thread_path)

        print(f"[Runner] Turn {self.turns}: invoking {role} ({agent_cfg['command']})...")
        success, output = invoke_agent(role, agent_cfg, prompt)

        if success:
            self.consecutive_failures = 0
            print(f"[Runner] {role} responded ({len(output)} chars). Appending to thread.md.")
            # Agent is expected to append itself via shell; if output is non-empty
            # and thread.md wasn't updated, we append on its behalf.
            append_to_thread(self.thread_path, output)
        else:
            self.consecutive_failures += 1
            print(f"[Runner] {role} failed (attempt {self.consecutive_failures}/3):\n{output}")
            if self.consecutive_failures >= 3:
                print(f"[Runner] 3 consecutive failures. Stopping. Fix the issue and restart.")
                self._stopped = True

    def is_stopped(self) -> bool:
        return self._stopped


# ---------------------------------------------------------------------------
# Watchdog integration
# ---------------------------------------------------------------------------

class ThreadFileHandler(FileSystemEventHandler):
    def __init__(self, runner: Runner, thread_path: Path):
        self.runner = runner
        self.thread_path = thread_path.resolve()

    def on_modified(self, event):
        if Path(event.src_path).resolve() == self.thread_path:
            self.runner.handle_change()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Agent Runner for spec-driven delivery kit")
    parser.add_argument("--workspace", required=True, help="Workspace root directory")
    parser.add_argument("--thread", required=True, help="Path to thread.md (relative to workspace)")
    parser.add_argument("--config", default="agents.yml", help="Path to agents.yml (relative to workspace)")
    args = parser.parse_args()

    workspace = Path(args.workspace).resolve()
    thread_path = (workspace / args.thread).resolve()
    config_path = (workspace / args.config).resolve()

    if not thread_path.exists():
        sys.exit(f"Error: thread.md not found at {thread_path}")

    config = load_config(config_path)
    validate_commands(config)

    runner = Runner(thread_path, config)

    # Fire once on startup to handle any pending Next: line
    runner.handle_change()

    if runner.is_stopped():
        return

    handler = ThreadFileHandler(runner, thread_path)
    observer = Observer()
    observer.schedule(handler, str(thread_path.parent), recursive=False)
    observer.start()

    print(f"[Runner] Watching {thread_path}")
    print(f"[Runner] Writer: {config['writer']['command']}  Reviewer: {config['reviewer']['command']}")
    print(f"[Runner] Stop: Ctrl-C or append 'Next: User' to thread.md")

    try:
        while not runner.is_stopped():
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[Runner] Interrupted.")
    finally:
        observer.stop()
        observer.join()


if __name__ == "__main__":
    main()

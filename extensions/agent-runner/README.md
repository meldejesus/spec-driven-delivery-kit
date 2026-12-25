# Agent Runner + Companion

**Quick start:** `extensions/agent-runner/companion`

Watches `thread.md` for changes and invokes the correct agent CLI automatically.
Replaces the tmux send-keys relay — no Enter, no TUI state issues, no pane coordination.

## Companion command

```bash
extensions/agent-runner/companion          # attach to active workflow thread
extensions/agent-runner/companion --solo   # standalone session, no ticket needed
```

The companion attaches to `thread.md` and routes automatically between Writer and Reviewer whenever either appends a `Next:` line. Stop it with Ctrl-C or append `Next: User` to thread.md.

---

## Install

```bash
pip install watchdog pyyaml
cp extensions/agent-runner/agents.yml.example agents.yml
# edit agents.yml — set writer/reviewer commands
```

## Usage

```bash
python3 extensions/agent-runner/runner.py \
  --workspace /path/to/workspace \
  --thread workflow/KIT2-010/thread.md
```

The runner fires once on startup (handles any pending `Next:` line), then watches
for changes. It stops automatically when it sees `Next: User`.

## Cross-vendor setup (Claude Writer + Codex Reviewer)

```yaml
# agents.yml
writer:
  command: claude
  args: ["--print"]
reviewer:
  command: codex
  args: ["-p"]
```

Both CLIs must be installed and authenticated before starting the runner.

## How it works

1. `thread.md` is modified (agent appends an entry)
2. Watcher fires within ~1 second
3. Runner reads the last `Next:` line
4. If `Next: Reviewer` → invokes reviewer CLI with recent thread context
5. Reviewer response is appended to `thread.md`
6. Watcher fires again → Writer is invoked
7. Repeat until `Next: User`

## Stop conditions

- `Next: User` in thread.md → runner prints `[Runner] Waiting for user.` and stops
- 3 consecutive CLI failures → runner stops and prints recovery instructions
- `max_turns` reached (default 20) → runner stops
- Ctrl-C

## Config reference

| Field | Default | Description |
|-------|---------|-------------|
| `max_turns` | 20 | Max agent turns before stopping |
| `context_lines` | 100 | Lines from end of thread.md passed as context |
| `writer.command` | — | CLI command for Writer turns |
| `writer.args` | `[]` | Args prepended before the prompt |
| `reviewer.command` | — | CLI command for Reviewer turns |
| `reviewer.args` | `[]` | Args prepended before the prompt |

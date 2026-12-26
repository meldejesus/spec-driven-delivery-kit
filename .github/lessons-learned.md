# Lessons Learned

Kit-development workspace lessons. Applied from ticket closeouts.

---

## Parallel-safe state design

Global files that multiple sessions read AND write will corrupt under parallel
agents. Per-ticket `.state.md` prevents this. Apply the same pattern to any new
state file: scope it to the entity, use a global pointer for discovery only.

*Source: KIT2-006*

---

## Multi-file pattern changes need explicit checklist coverage

When applying the same change to N files, the review stage should explicitly
enumerate all N files and verify each one. The plan's task list is the
checklist — reviewers should trace every file named in the plan against the
diff.

*Source: KIT2-006*

---

## Runtime state files must be seed files

Files that hold live session or user content (`active-workflow.md`,
`.sessions.md`, `BACKLOG.md`) must be declared as seed paths in the installer.
Kit-managed files are overwritten on reinstall — destructive for state files.

*Source: KIT2-006*

---

## File-system events over TUI keystrokes for inter-agent signalling

`tmux send-keys` cannot reliably submit input to a TUI. Use watchdog file-system
events instead: agents append to a shared file, a runner watches for changes
and invokes the next agent CLI as a subprocess. No Enter, no pane state.

*Source: KIT2-010*

---

## Prefer subprocess over SDK for vendor-agnostic agent invocation

Running `claude --print` or `codex -p` as a subprocess requires no SDK
integration, handles auth automatically, and makes cross-vendor swaps a
config-only change. Use subprocess when the goal is invoking an agent CLI,
not when you need fine-grained API control.

*Source: KIT2-010*

---

## Agents return text; runners handle file writes

When invoking an agent via CLI subprocess, do not ask the agent to write files.
Agents may be sandboxed to their own workspace. Instead, ask the agent to
return plain text, and have the calling process append to the target file.

*Source: KIT2-010*

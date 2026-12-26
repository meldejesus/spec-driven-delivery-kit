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

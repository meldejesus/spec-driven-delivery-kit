# Structure

The kit has two shapes:

1. Source repository shape.
2. Installed workspace shape.

The source repository is organized for maintenance and eventual public sharing:

```text
docs/
install/
templates/v2/
extensions/
examples/
```

The installed workspace is organized for agent discovery:

```text
workspace/
  AGENTS.md
  .github/
  .copilot/
  workflow/
    tickets/
    refinement/
    spikes/
    code-review/
```

Agents read files relative to the active workspace. They do not automatically
look inside a sibling kit repository.

The installer bridges those two shapes by copying or symlinking files from
`templates/v2/` and selected `extensions/` into the target workspace.

## Core

`templates/v2/` contains the minimum workflow files:

- `AGENTS.md`
- `.github/agents/`
- `.github/prompts/`
- `.github/skills/`
- `.github/how-to/`
- `.copilot/`
- `workflow/`

## Extensions

Extensions are useful but not required for the core Contract -> Plan ->
Implement -> Review -> Closeout workflow.

Current extensions:

- `extensions/worklog/`
- `extensions/cleanup/`
- `extensions/codex/`

Install them with:

```bash
./install/install-to-workspace.sh --target /path/to/workspace --all
```

## Private Material

Live ticket outputs and logs live inside `workflow/` — not in separate sibling
directories:

```text
workspace/workflow/
  PROJECT-123/          Active ticket artifacts
  .archive/             Closed tickets (moved here at closeout)
  log/                  Daily log and dashboard (worklog extension)
```

If you need an off-workspace private backup, mirror `workflow/.archive/` and
`workflow/log/` to a private directory outside the workspace.

# Agent instructions for Hermes WebUI

This file is the shared entry point for AI assistants working in this
repository. Keep it project-specific and safe to publish. Do not put personal
machine setup, private network details, credentials, tokens, or local-only
workflow notes here.

## Read first

Before making changes, read:

1. `README.md`
2. `CONTRIBUTING.md`
3. `docs/CONTRACTS.md`
4. `CHANGELOG.md`

For architecture, testing, or setup work, also read the matching reference:

- `ARCHITECTURE.md` for design constraints and current module layout
- `TESTING.md` for local verification commands and manual test guidance
- `docs/onboarding.md` for first-run onboarding behavior
- `docs/troubleshooting.md` for diagnostic flows
- `docs/rfcs/README.md` for larger RFCs and state/durability contracts

For UI or UX work, read `docs/UIUX-GUIDE.md` and `DESIGN.md` before
changing layout, interaction flow, themes, chat rendering, or composer chrome.

## Onboarding and reinstall support

If the task involves install, reinstall, bootstrap, first-run onboarding,
provider setup, local model server setup, Docker onboarding, WSL onboarding, or
support for a failed first run, read `docs/onboarding-agent-checklist.md`
before running commands or inspecting logs.

Follow that checklist's safety rules:

- use isolated `HERMES_HOME` and `HERMES_WEBUI_STATE_DIR` for trials unless the
  human explicitly asks to use real state
- do not delete or overwrite a real `~/.hermes` directory without explicit
  approval
- do not print API keys, OAuth tokens, cookies, full `.env` files, full
  `auth.json` files, or password hashes
- collect non-secret status and log evidence before recommending a fix

## Contribution style

- Keep one logical change per PR; split unrelated refactors or cleanup.
- Read `docs/CONTRACTS.md` and the linked contract/RFC for the touched
  subsystem before editing.
- Prefer the existing Python + vanilla JavaScript structure. Do not add
  dependencies, build tools, frameworks, or long-lived processes without clear
  justification and a rollback story.
- Update docs when changing setup, onboarding, runtime behavior, architecture,
  testing guidance, or user-facing workflows.
- Update `CHANGELOG.md` for user-visible behavior, setup, workflow, or
  documentation changes that should be release-note ready.
- For UI or UX changes, include before/after evidence and test relevant
  desktop, narrow, and mobile states.
- For behavior changes, add or update automated tests where practical and list
  the manual verification performed.
- For runtime, streaming, recovery, replay, compression, or sidebar metadata
  changes, name the state layer being mutated and prove the relevant invariant.

## Local state and secrets

Hermes WebUI can read and write real agent state, sessions, workspaces,
credentials, and cron data. Treat local validation as potentially destructive
unless you have confirmed the active state directories.

Prefer isolated trial state for experiments:

```bash
HERMES_HOME=/tmp/hermes-webui-agent-home \
HERMES_WEBUI_STATE_DIR=/tmp/hermes-webui-agent-state \
HERMES_WEBUI_PORT=8789 \
python3 bootstrap.py
```

Do not include private machine instructions in this tracked file. Use a
git-ignored local note for personal workflow details.

## Cursor Cloud specific instructions

### Scope for UI personalization

Do **not** install Hermes Agent just to work on WebUI appearance, layout,
themes, skins, i18n, or static JS/CSS. That is overkill for UI work. Run the
WebUI agent-free (same pattern as `tests/browser_smoke.py` / CI).

Chat, memory, skills, and provider onboarding need Hermes Agent on the same
host — deploy WebUI next to an existing Agent install for that path. Prefer
the operator's existing Agent host over a second Agent install in the cloud VM.

### Agent-free UI server (default for this environment)

```bash
mkdir -p /tmp/hermes-webui-dev/{home,state/no-agent,workspace}
HERMES_HOME=/tmp/hermes-webui-dev/home \
HERMES_WEBUI_STATE_DIR=/tmp/hermes-webui-dev/state \
HERMES_WEBUI_AGENT_DIR=/tmp/hermes-webui-dev/state/no-agent \
HERMES_WEBUI_WORKSPACE=/tmp/hermes-webui-dev/workspace \
HERMES_WEBUI_PORT=8789 \
HERMES_WEBUI_SKIP_ONBOARDING=1 \
.venv/bin/python server.py
```

Health: `curl http://127.0.0.1:8789/health` → `{"status":"ok",...}`.

Appearance personalization (theme/skin/bot name/language) is via Settings →
Aparência / `POST /api/settings` and does not require Agent. See `THEMES.md`
and `TESTING.md` for lint/test commands (`npm run lint:runtime`,
`python3 scripts/ruff_lint.py --diff origin/master`,
`pytest tests/ -v --timeout=60`).

### Gotchas

- Ensure `~/.local/bin` is on `PATH` (user pip installs `pytest`/`ruff` there).
- Pin optional MCP SDK to `mcp>=1.9,<2` — `mcp` 2.x removed `Server.list_tools`
  and breaks `tests/test_mcp_server.py` / `mcp_server.py`.
- `python3-venv` is required for `.venv`; bootstrap/`server.py` can also use
  the venv once created.
- Prefer isolated `/tmp/hermes-webui-dev/*` state; never touch a real
  `~/.hermes` unless the human explicitly asks.

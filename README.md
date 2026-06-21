# Vibe Coding for Kodular and MIT App Inventor 2

A public starter kit for using AI to plan, inspect, revise, and review Kodular and MIT App Inventor 2 `.aia` projects without leaking secrets or breaking project compatibility.

This repo is intentionally small. It gives you:

- a repeatable AI workflow for turning app ideas into screen maps and block plans
- public-safe templates for briefs, prompts, reviews, and handoffs
- lightweight Python helpers for unpacking, inspecting, and repacking `.aia` archives
- safety checks for credentials, assets, extensions, and manual import testing

It does not include private app source, real credentials, or generated production projects.

## Quick Start

```powershell
python .\scripts\inspect_aia.py .\path\to\project.aia --output .\tmp\summary.json
python .\scripts\unpack_aia.py .\path\to\project.aia .\tmp\project --force
python .\scripts\pack_aia.py .\tmp\project .\dist\project-updated.aia --force
```

Use the templates in this order:

1. Fill out `templates/app-brief.md`.
2. Build a screen and block plan with `templates/screen-map.md`.
3. Ask an AI assistant to make a narrow change using `templates/ai-prompt.md`.
4. Review the result with `templates/review-checklist.md`.
5. Record what changed in `templates/handoff-note.md`.

## Vibe Coding Workflow

1. Describe the user journey before touching blocks.
2. Inspect the existing `.aia` before asking AI to edit it.
3. Map every requested behavior to a screen, component, and block event.
4. Make one small change at a time.
5. Repack the `.aia` and import it manually into Kodular or MIT App Inventor 2.
6. Test the app on the target device or companion app.

## Repo Safety Rules

- Do not commit real `.aia` projects that contain secrets.
- Do not commit extracted project folders from client or private apps.
- Do not put API keys, Firebase tokens, service URLs with write access, or signing material in prompts or issues.
- Rotate credentials if they were ever embedded in a shared `.aia`.
- Treat AI output as a draft until it imports and runs in the target builder.

## Contents

- `docs/aia-structure.md`: how `.aia`, `.scm`, `.bky`, assets, and metadata fit together
- `docs/ai-workflow.md`: a practical AI-assisted editing process
- `docs/safety-checklist.md`: public sharing and import checks
- `scripts/`: small Python utilities for `.aia` archive work
- `templates/`: reusable planning and review documents

## Requirements

- Python 3.9 or newer
- Git
- Kodular or MIT App Inventor 2 for final manual import testing

No package install is required for the included scripts.

## License

MIT

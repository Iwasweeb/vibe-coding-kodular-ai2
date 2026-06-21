# AI Workflow

Use this workflow when you want AI to help write or revise Kodular or MIT App Inventor 2 compatible project files.

## 1. Write the App Brief

Start with:

- target user
- core job the app should perform
- required screens
- required device features such as camera, location, storage, or sensors
- data sources and whether they require secrets
- manual testing target: emulator, companion app, or Android device

Use `templates/app-brief.md`.

## 2. Inspect the Existing Project

Before asking AI to edit files, inspect the `.aia`:

```powershell
python .\scripts\inspect_aia.py .\path\to\project.aia --output .\tmp\summary.json
```

Use the summary to identify:

- screen names
- component names
- asset names
- project package path
- whether block files exist

## 3. Build a Screen Map

For each screen, define:

- purpose
- visible components
- user actions
- block events
- data read/write behavior
- navigation target

Use `templates/screen-map.md`.

## 4. Ask for One Narrow Change

Good AI request:

```text
Update only the Login screen. Add validation before navigation. Keep existing component names. Do not rename package paths. Return changed files and explain manual import checks.
```

Risky AI request:

```text
Make the whole app better.
```

Use `templates/ai-prompt.md`.

## 5. Repack and Import

After a change:

```powershell
python .\scripts\pack_aia.py .\tmp\project .\dist\project-updated.aia --force
```

Then manually import the output `.aia` into Kodular or MIT App Inventor 2. A repacked archive is not enough proof that the builder accepts the project.

## 6. Review and Handoff

Use:

- `templates/review-checklist.md`
- `templates/handoff-note.md`

Record what changed, what was tested, and what still needs manual verification.

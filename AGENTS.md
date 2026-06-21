# AGENTS.md

## Project Role

This repo is a public documentation and helper-script starter for AI-assisted Kodular and MIT App Inventor 2 work.

## Ground Rules

- Keep the repo public-safe.
- Do not add real client `.aia` files, extracted private projects, credentials, screenshots with secrets, or service tokens.
- Prefer short docs, small examples, and standard-library Python.
- Keep helper scripts generic and compatible with Windows PowerShell.
- Do not add dependencies unless there is a clear need and the README is updated.

## Coding Rules

- Use Python standard library only for scripts unless explicitly approved.
- Keep command examples copy-paste friendly for PowerShell.
- Preserve `.aia` archive structure when unpacking and repacking.
- Treat `.scm` as wrapped JSON and `.bky` as XML when inspecting or editing.

## Verification

Before reporting success after script changes, run:

```powershell
python -m py_compile .\scripts\*.py
python -m unittest discover -s tests
```

For documentation-only changes, inspect the touched files and run `git status --short`.

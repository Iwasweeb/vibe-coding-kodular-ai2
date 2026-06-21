# Safety Checklist

Use this checklist before sharing prompts, issues, pull requests, or `.aia` files publicly.

## Secrets

Remove or rotate:

- Firebase keys, tokens, database URLs with write access, and service credentials
- Google Maps, Vision, OCR, Cloudinary, OpenAI, or other API keys
- Apps Script web app URLs that allow privileged writes
- signing keys, keystores, and passwords
- private webhook URLs

## Project Files

Do not publish:

- real private `.aia` files
- extracted private `src/`, `assets/`, or `youngandroidproject/` folders
- screenshots showing keys, tokens, private user data, or admin panels
- generated APK/AAB files from a private app

## AI Prompt Hygiene

Before sending project text to AI:

- replace real keys with placeholders
- remove private user data
- summarize behavior instead of pasting full sensitive files
- ask for a patch or plan scoped to the smallest relevant screen

## Compatibility Checks

After AI changes project files:

- confirm `.scm` files still contain valid wrapped JSON
- confirm `.bky` files are valid XML
- confirm component names match block references
- confirm all referenced assets exist
- import the final `.aia` into the target builder
- run the changed flow in companion app, emulator, or Android device

## Public Repo Rule

Public repos should contain templates, scripts, sanitized examples, and documentation. Keep real app source and customer-specific project exports in private storage.

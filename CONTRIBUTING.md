# Contributing

Thanks for improving this starter.

## What Fits

- clear docs for Kodular or MIT App Inventor 2 workflows
- public-safe templates
- small standard-library Python helpers
- tests for helper scripts

## What Does Not Fit

- private `.aia` projects
- extracted client project folders
- real credentials, endpoints with write access, or signing keys
- generated apps that have not been imported and tested manually

## Pull Request Checklist

- The change is public-safe.
- Scripts use only Python standard library.
- `python -m py_compile .\scripts\*.py` passes.
- `python -m unittest discover -s tests` passes when scripts changed.
- README or docs are updated when behavior changes.

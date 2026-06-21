# AIA Structure

An `.aia` file is a zip archive used by Kodular and MIT App Inventor 2. The exact project can vary, but most projects follow this shape:

```text
youngandroidproject/project.properties
src/<package path>/<ScreenName>.scm
src/<package path>/<ScreenName>.bky
assets/<files>
```

## Key Files

### `youngandroidproject/project.properties`

Project identity and builder metadata live here. Preserve it unless you are intentionally renaming the app package or migrating the project.

### `.scm`

Designer files describe screens and component trees. They usually contain JSON wrapped like this:

```text
#|
$JSON
{ ... }
|#
```

When editing `.scm` files:

- keep JSON valid inside the wrapper
- keep component names stable if blocks reference them
- keep parent containers and child component nesting consistent

### `.bky`

Block files are XML. They represent event handlers, procedures, variables, and block logic.

When editing `.bky` files:

- keep XML valid
- keep event names aligned with component names from `.scm`
- prefer extending existing block logic instead of rewriting everything

### `assets/`

Images, sounds, media, CSV files, and other app resources usually live here. If a component references an asset, the file must exist in the archive.

## Common AI Failure Modes

- A component is renamed in `.scm` but old block references remain in `.bky`.
- A screen is added without matching `.scm` and `.bky` files.
- The JSON wrapper around `.scm` content is broken.
- XML is not well-formed after a block edit.
- A media component points to an asset that is missing.
- The AI invents an extension, component, property, or block that the builder does not support.

## Practical Rule

Ask AI for a screen map and block plan before asking it to change files. The best edits are small, named, and easy to import-test.

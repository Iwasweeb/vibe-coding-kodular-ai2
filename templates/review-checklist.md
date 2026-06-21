# Review Checklist

## Archive

- [ ] `.aia` repacked successfully.
- [ ] Archive contains `youngandroidproject/project.properties`.
- [ ] Screen `.scm` and `.bky` files are paired where expected.
- [ ] Assets referenced by components exist.

## Designer

- [ ] `.scm` JSON wrappers are intact.
- [ ] Component names are stable.
- [ ] New components have clear names.

## Blocks

- [ ] `.bky` XML is valid.
- [ ] Event handlers reference existing components.
- [ ] Navigation targets exist.
- [ ] Validation runs before data writes or navigation.

## Safety

- [ ] No real keys or tokens are committed.
- [ ] No private user data appears in prompts, docs, or issues.
- [ ] External services are documented as placeholders unless configured privately.

## Manual Test

- [ ] Imported into target builder.
- [ ] Changed screen opens.
- [ ] Changed flow runs on target device or companion app.
- [ ] Failure states were tested.

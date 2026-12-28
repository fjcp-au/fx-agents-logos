# Technical design

This repo is assets and microspace config, with no code. Its layout is the whole design.

## Layout

- `logos/macroscope-family/<family>/`: one folder per family, holding the files for each `<name>`.
- `logos/macroscope-family/family-overview.png`: the contact sheet.
- `logos/claude-logo.svg`: the Claude mark, for reference.
- `docs/images/logo.svg`: the README's logo, a copy of the microagent icon. The README links to it by this path.
- `README.md`: the mapping of repos to logos, and the links to these docs.

## Naming

- Each `<name>` has the same file set: `<name>-icon.svg`, `<name>.svg`, `<name>-lockup.svg`, PNGs at 16, 32, 64, 128, 256, 512 and 1024 px, `<name>.iconset/` and `<name>.icns`.
- The family folder is the family's short name (`macroscope/`, `scopes/`, `microagent/`, `tools/`, `gateway/`), not the repo's name.

## Paths other repos depend on

- A repo that copies a logo names its path, `logos/macroscope-family/<family>/`. A rename here breaks those copies and any doc that names the path, such as fx-macroscope's technical design. Change them together, in each repo's own branch.
- The README's logo path, `docs/images/logo.svg`, is relative to this repo.

## Git and sandbox

- Work lands on `main`, with feature work on its own branch and fast-forwarded in.
- `.gitignore` keeps `/tmp/*` out, and ignores `*.zip`.
- The microspace's sandbox rules (`.microspace/config.toml`) allow writes only to `logos/`, `docs/`, `README.md`, `.gitignore` and `tmp/`, plus the mailbox. The shipped defaults supply the rest.
- The mailbox, `.microspace/mail/`, is committed for its archive.

## Checks

- `fx-microharness --check` confirms the microspace config.
- There are no tests. Changes are checked by viewing the renders and by reading the README links.

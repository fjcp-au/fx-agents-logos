# fx-agents logos

<img src="docs/images/logo.svg" alt="microagent logo" width="128">

The suite's logos: the macroscope family, in `logos/macroscope-family/`.


## The logo family: `logos/macroscope-family/`

- One folder per family: `macroscope/`, `scopes/` (microscope), `microagent/`, `tools/` (microtools), `gateway/` (microgateway)
- Each folder holds, for its `<name>`:
  - `<name>-icon.svg`: rounded app icon
  - `<name>.svg`: square
  - `<name>-lockup.svg`: with the name
  - PNGs from 16 to 1024 px
  - `<name>.iconset` and `<name>.icns`
- `family-overview.png` is the contact sheet of the whole family
- `logos/claude-logo.svg` is Anthropic's Claude mark, kept for reference and mapped to no repo


### Which repo gets which logo

- A repo uses its own logo; failing that, its parent folder's; failing that, microagent's
- Repos copy their logo from `logos/macroscope-family/<family>/<name>-icon.svg`

| Logo         | Folder        | Repos                                                                                                                                                                                    |
| ------------ | ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| macroscope   | `macroscope/` | fx-macroscope; fx-isoscope too, by choice, so FXIsoscope's icon matches FXMacroscope's                                                                                                   |
| microscope   | `scopes/`     | fx-microscope                                                                                                                                                                            |
| microagent   | `microagent/` | fx-microharness, fx-microclaude, fx-microloop; by the fallback, fx-macroharness, fx-nanovisor and the `_common/` repos (fx-agents-arch, fx-agents-logos, fx-macromail, fx-microprotocol) |
| microtools   | `tools/`      | fx-microskills, fx-microtoolbox, fx-nanomcp                                                                                                                                              |
| microgateway | `gateway/`    | fx-microproxy                                                                                                                                                                            |


## Designs

- [Functional design](docs/functional-design.md): what the assets are for, and the rule for picking a logo
- [Technical design](docs/technical-design.md): the layout, the naming and the paths other repos depend on


## Checks

- `scripts/check_artwork.py` checks that each family has its files and that every SVG, PNG and icns is sound
- It runs on GitHub by hand (the `ci` workflow, started with `workflow_dispatch`), or locally with `uv run --no-project python scripts/check_artwork.py`


## Licence

- MIT, see [LICENSE](LICENSE)

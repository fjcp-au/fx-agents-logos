# Functional design

This repo holds the logo assets of the fx-agents suite. It has no program, no tests and no release.

## Purpose

- Give each repo of the suite its logo, so the apps and their docs look like one family.
- Keep the logos in one place, so a repo copies its icon from here rather than keeping its own.
- Keep the README as the record of which repo gets which logo.

## Who uses it

- **Repo engineers:** copy a logo's icon from the family folder into their repo.
- **The human:** reads the README for the mapping, and the family overview for the look of the set.
- **Agents:** read the mapping rule before they pick a logo for a new repo.

## What it holds

- **The macroscope family:** one folder per family (`macroscope/`, `scopes/`, `microagent/`, `tools/`, `gateway/`).
- **Per logo:** a rounded app icon, a square mark, a lockup with the name, PNGs from 16 to 1024 px, and the macOS iconset and icns.
- **Overview:** `family-overview.png`, the contact sheet of the whole family.
- **Reference:** `logos/claude-logo.svg`, Anthropic's Claude mark. No repo uses it.
- **The README's own logo:** `docs/images/logo.svg`, a copy of the microagent icon.

## Rules for picking a logo

- A repo uses its own logo.
- Failing that, it uses its parent folder's logo.
- Failing that, it uses microagent's logo.
- A repo copies its icon from `logos/macroscope-family/<family>/<name>-icon.svg`.

## Not in scope

- Code, builds, tests, tags and releases.
- Logo design work. This repo keeps the assets as they are delivered.

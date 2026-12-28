# Contributing to this fork

This repository is the ikimukti fork of
[Akkitto/Tauridium](https://github.com/Akkitto/Tauridium). The `master`
branch mirrors upstream; the hardened fork build lives on the
`fork-aman-ikimukti` branch and is published as `fork-aman-*` releases
(local accountless mode only, notify-only updater, bundled recipes only).
Please state in every issue/PR which branch and build you used.

## Before you start

- Read `AGENTS.md` — it is the authoritative engineering guide
  (architecture, commit dialect, required validation, release rules).
- Customer-facing documentation and changelog entries are English
  (`AGENTS.md`, Engineering rules).
- Never post credentials, tokens, private profiles/backups, raw logs, or
  working exploit details in public issues or PRs (see `SECURITY.md`).
  Use the private vulnerability reporting channel for security reports.

## Development

`just` is the development entry point (see `README.md`, Development):

```sh
just init
just run
```

Quality gates before shipping (from `README.md` and `AGENTS.md`):

```text
just fmt-check
just lint
just check
just test
just build
```

Also run `tools/validate_release.py`, keep the Git status clean, and run
`git diff --check`. If a gate cannot run in your environment, say so
exactly — never claim it passed. These commands are taken from the
repository docs; they were not re-verified by the audit that added this
file.

## Commits and pull requests

- Use the Capitalized Conventional Commits dialect in `AGENTS.md`
  (`Feat`, `Fix`, `Sec`, `Opt`, `Struct`, `Op`, `Build`, `CI`, `Dep`,
  `Test`, `Doc`, `Fmt`, `Proj`, `Prog`, `Gen`, `Release`, `Revert`).
- Keep commits focused; preserve existing history; do not rewrite another
  contributor's commits or Git identity.
- Fork-specific changes should target the fork branch, not silently
  diverge `master` from upstream. Explain any upstream divergence in the
  PR description.

## Issues

Use the issue templates. Every report needs checkable evidence: version
and build (upstream or fork-aman), OS/compositor/GPU where relevant,
steps to reproduce, and file/line or log excerpts with secrets removed.

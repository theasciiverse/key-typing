# Changes from upstream

This is the Asciiverse packaging of [key](https://github.com/12errh/key) by
12errh (MIT, `LICENSE`), a typing trainer for the terminal in Rust and
Ratatui. This repository is a fork of it; upstream is the `upstream` remote.
The build is upstream's main at `6bc6cf7` (2026-12-27), which has the scoring
and input fixes made after its 0.1.1. The `asciiverse` branch carries the
changes below.

## Code

- **Session log.** `RUST_LOG=debug key 2>key.log` records every event as it
  arrives, changes of screen, each result, and the progress of a test twice a
  second, through `log` and `env_logger`. Off unless `RUST_LOG` is set
  (`src/main.rs`).

## Packaging

- The catalog lists it as `key-typing`, since `key` alone is a very general
  command name; the program itself is still `key`.
- `.github/workflows/asciiverse-release.yml`: av archives for Linux (static
  musl, x86-64 and ARM64), Windows (x86-64 and ARM64) and macOS (Intel and
  Apple silicon), plus SHA256SUMS.
- Upstream's `release.yml` is removed on this branch: it fires on any `v*`
  tag, ours included.
- `asciiverse/record-preview.sh` and `asciiverse/drive.py`: the catalog
  preview.

<p align="center"><a href="https://asciiverse.sh"><img src="https://asciiverse.sh/img/logo.png" alt="Asciiverse: where text comes alive" width="396"></a></p>

> Part of [Asciiverse](https://asciiverse.sh), a free collection of over 400 terminal games and programs, old and new, installed and launched by one small client, [av](https://asciiverse.sh/get-av.html). To play this one: `av install key-typing`

> This is the Asciiverse packaging, a fork of [12errh/key](https://github.com/12errh/key), the original. What changed is in [PATCHES.md](PATCHES.md).

# key

<p align="center">
  <img src="assets/key.png" alt="key terminal typing trainer" width="900" />
</p>

<p align="center">
  A tiny, beautiful typing trainer for the terminal.
</p>

## Preview

<p align="center">
  <img src="assets/home.png" alt="key home screen" width="49%" />
  <img src="assets/typing.png" alt="key typing screen" width="49%" />
</p>

`key` is a Monkeytype-inspired typing test that runs as a lightweight native TUI.
No browser. No Electron. No runtime.

## Highlights

- **Lightweight native binary** — Rust + Ratatui + Crossterm.
- **Tiny footprint** — ~0.6 MB release binary (x86_64 Linux, stripped) and ~3 MB peak RAM in a 100x30 terminal (measured on the dev machine).
- **Typing modes** — `time` (15/30/60/120), `words` (10/25/50/100), `quote` (short/medium/long).
- **Live feedback** — WPM, accuracy, timer/progress, and clear typed/typo styling.
- **Results** — WPM, raw WPM, accuracy, consistency, char breakdown, personal best, graph.
- **8 themes** — truecolor themes, Catppuccin Mocha by default.
- **No runtime assets** — built-in word list and quotes.
- **Optional persistence** — config/history saved locally (or disabled with `--no-save`).

## Install

### Linux / macOS

```bash
curl -fsSL https://raw.githubusercontent.com/12errh/key/main/install.sh | sh
```

Then run:

```bash
key
```

### Windows (PowerShell)

```powershell
irm https://raw.githubusercontent.com/12errh/key/main/install.ps1 | iex
```

Then run:

```powershell
key
```

### From source

```bash
git clone https://github.com/12errh/key.git
cd key
cargo build --release
```

Run it:

```bash
# Linux / macOS
./target/release/key

# Windows
.\target\release\key.exe
```

The release profile is tuned for size (`opt-level = "z"`, LTO, `codegen-units = 1`, `panic = "abort"`, `strip = true`).

## Usage

```bash
key                         # start the TUI
key --mode words --words 25
key --time 60
key --quote short
key --theme nord
key --no-save
key --themes
key --help
```

## Controls

### Home

| Key | Action |
|---|---|
| `Enter` | Start test |
| `Tab` / `←` `→` | Change mode |
| `↑` `↓` | Change option |
| `t` | Cycle theme |
| `p` | Toggle punctuation |
| `n` | Toggle numbers |
| `s` | Toggle live stats |
| `?` | Help |
| `Esc` | Quit |

### Typing

| Key | Action |
|---|---|
| Type | Start/continue typing |
| `Backspace` | Fix a typo |
| `Ctrl+W` | Clear current word |
| `Tab` | New test |
| `Esc` | Back home |
| `Ctrl+C` | Quit |

### Results

| Key | Action |
|---|---|
| `Enter` / `Tab` | Next test |
| `Esc` | Home |
| `Ctrl+C` | Quit |

Global shortcuts also work anywhere: `Ctrl+T` theme, `Ctrl+P` punctuation, `Ctrl+N` numbers, `Ctrl+L` live stats, `Ctrl+C` quit.

## CLI options

```text
-h, --help             Show help
-V, --version          Print version
    --themes           List themes
    --theme <name>     Start with a theme
    --mode <mode>      time | words | quote
    --time <seconds>   15, 30, 60, 120
    --words <count>    10, 25, 50, 100
    --quote <length>   short | medium | long
    --punctuation      Enable punctuation
    --numbers          Enable numbers
    --live-stats       Show live WPM/accuracy
    --no-live-stats    Hide live WPM/accuracy
    --no-save          Do not write config/history this session
```

Command-line flags apply to the current session. Config/history are only written by in-app changes (and history is only written when a test finishes) unless `--no-save` is set.

## Files

- Linux/macOS config: `$XDG_CONFIG_HOME/key/config` (fallback `~/.config/key/config`)
- Linux/macOS history: `$XDG_DATA_HOME/key/history.tsv` (fallback `~/.local/share/key/history.tsv`)
- Windows config: `%APPDATA%\key\config`
- Windows history: `%LOCALAPPDATA%\key\history.tsv`

## How stats work

- **Net WPM** counts correct characters (including spaces) as 5 chars per word.
- **Raw WPM** counts all typed characters (including spaces) as 5 chars per word.
- **Accuracy** is based on correct vs incorrect typed characters.
- Backspace can fix text, but corrected mistakes still count in accuracy.

## Development

```bash
cargo test
cargo run
cargo build --release
```

Project layout:

```text
src/
  app.rs      # app state / input handling
  cli.rs      # CLI parsing and help
  config.rs   # config load/save
  content.rs  # modes, word list, quotes, generator
  engine.rs   # typing engine and metrics
  history.rs  # TSV history/personal bests
  themes.rs   # built-in themes
  ui/         # Ratatui rendering
```

## License

[MIT](LICENSE)

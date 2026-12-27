#!/bin/sh
# Records the 100x30 catalog preview, asciiverse/key-typing.cast
# (hub/RECORDING.md): the themes, 25 words and a medium quote, played by
# asciiverse/drive.py. asciinema records a tmux pane (own socket, no status
# line, no user config) that drive.py reads and types into. Needs
# asciinema 3 and tmux.
#   asciiverse/record-preview.sh target/release/key
set -eu
binary=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
out=$here/key-typing.cast
home=$(mktemp -d)
trap 'tmux -L avrec kill-server 2>/dev/null; rm -rf "$home"' EXIT
mkdir "$home/bin" && cp "$binary" "$home/bin/key"
cd "$home"  # nothing in the recording names a local path
export HOME="$home" XDG_CONFIG_HOME="$home/config" XDG_DATA_HOME="$home/data" PATH="$home/bin:$PATH" TERM=xterm-256color COLORTERM=truecolor LANG=C.UTF-8
tmux -L avrec -f /dev/null new-session -d -s rec -x 100 -y 30 "key --mode words --words 25" \; set -g status off
python3 -I "$here/drive.py" avrec rec &
asciinema rec --headless --overwrite -q \
  --window-size 100x30 --idle-time-limit 2 \
  --capture-env "TERM,COLORTERM,LANG" --title "key" \
  --command "tmux -L avrec attach -t rec" "$out"
wait

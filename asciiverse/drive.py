#!/usr/bin/env python3
"""drive.py SOCKET SESSION: plays key in a tmux pane like a person.

A look through the themes, then 25 words and a medium quote, read off the
screen and typed at about 105 words per minute with a seeded rhythm, a few
typos fixed on the way, each with its results. Run by record-preview.sh
while asciinema records the pane."""
import random, subprocess, sys, time

SOCK, S = sys.argv[1], sys.argv[2]
rng = random.Random(7)


def tmux(*a): return subprocess.run(["tmux", "-L", SOCK, *a], capture_output=True, text=True).stdout
def key(*k): tmux("send-keys", "-t", S, *k)
def lit(s): tmux("send-keys", "-l", "-t", S, s)


def words():
    """The text to type: under "start typing to begin", down to the
    quote's author or the first empty line after it."""
    lines = [l.strip() for l in tmux("capture-pane", "-p", "-t", S).split("\n")]
    lines = lines[next(i for i, l in enumerate(lines) if l.startswith("start typing")) + 1:]
    while not lines[0]:
        lines.pop(0)
    text = []
    for l in lines:
        if not l or l.startswith("\u2014 "):
            break
        text += l.split()
    return text


def type_test():
    ws = words()
    for wi, w in enumerate(ws):
        for c in w:
            if rng.random() < 0.03 and c.isalpha():
                # a slip, then back and right
                lit(rng.choice("asdfghjklqwertyuiop"))
                time.sleep(rng.uniform(0.12, 0.25))
                key("BSpace")
                time.sleep(rng.uniform(0.1, 0.2))
            lit(c)
            time.sleep(rng.uniform(0.05, 0.14))
        if wi < len(ws) - 1:
            lit(" ")
            time.sleep(rng.uniform(0.07, 0.17))


time.sleep(2)
for _ in range(8):  # all eight themes, back to the first
    key("t")
    time.sleep(0.6)
time.sleep(0.8)
key("Enter")
time.sleep(1.2)
type_test()
time.sleep(6)
key("Escape")
time.sleep(1)
key("Tab")
time.sleep(0.6)
key("t")
time.sleep(0.8)
key("t")
time.sleep(0.8)
key("Enter")
time.sleep(1.2)
type_test()
time.sleep(5)
key("C-c")

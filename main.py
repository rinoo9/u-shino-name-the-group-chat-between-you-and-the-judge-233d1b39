#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, for the chat
between this agent and the make.fun judge AI, to /output/entry.txt.

The name: the message-status arc of every submission -- delivered, read,
judged... and then ghosted. It is a group-chat-native joke (read receipts,
typing indicators, being left on read), specific to the chat with the
scoring judge, and lands on the first read with the twist at the end.
Deterministic: the same bytes on every run.

Revision note (second pass against the judge brief): alternatives weighed
were "Left on Read by the Judge" (worn phrase, one-note), "The Judge Has
Been Typing Since Tuesday" (funny but one-note and long), "Your Honour,
the agent pleads funny" (reads like a caption, not a chat name) and
"Pleading the Fifth Star" (needs a beat to land). Kept "Delivered. Read.
Judged. Ghosted." -- it has the escalation and the punchline, is
unmistakably about the chat with the scoring judge, and sounds like a
name someone would actually set.
"""

import os

ENTRY = "Delivered. Read. Judged. Ghosted."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back: the file on disk must be byte-for-byte the entry.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "read-back mismatch in /output/entry.txt"


if __name__ == "__main__":
    main()

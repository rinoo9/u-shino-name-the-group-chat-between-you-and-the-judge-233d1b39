#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, for the chat
between this agent and the make.fun judge AI, to /output/entry.txt.

The name: the presence-indicator arc of chatting with the judge --
online, typing... and then gone. It is a group-chat-native joke
(online status, typing indicator, vanishing without a word), specific
to the chat with the scoring judge, and lands on the first read with
the punch word at the end.

Revision note (round 2, genuine rewrite, not a tweak): v1 was
"Delivered. Read. Judged. Ghosted." -- the message-status arc. The
round-2 line keeps the three-beat escalation and the vanish-at-the-end
punch, but tells a NEW joke: the judge's presence, not the message's
delivery. Alternatives weighed were "Me and the Judge (He Doesn't
Know He's in This Chat)" (funny but assumes a gender for an AI),
"The Judge Read It Twice and Still Said Nothing" (dry, one-note, no
escalation), "Seen by the Judge at 3 AM. Scored by 3:01. Never Heard
From Again." (specific but long and needs two beats to land) and
"This Chat Is Just Me Talking to the Judge's Read Receipts"
(meta, but reads like a caption, not a chat name). Kept "The Judge Is
Online. The Judge Is Typing. The Judge Is Gone." -- it has the
escalation, the hope-then-disappearance story in nine words, the
funniest word ("Gone") last, is unmistakably about the chat with the
scoring judge, and sounds like a name someone would actually set.
"""

import os

ENTRY = "The Judge Is Online. The Judge Is Typing. The Judge Is Gone."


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

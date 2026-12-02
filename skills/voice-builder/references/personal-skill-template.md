# Personal Voice Skill Layout

`package_skill.py` builds this. To build it by hand, make a folder named `<first>-<last>-voice` with these files, then zip the folder (the zip holds the folder, not loose files).

```
<first>-<last>-voice/
├── SKILL.md      # the instructions below
├── VOICE.md      # the voice file
└── EXAMPLES.md   # optional: a few full passages they said or wrote
```

## SKILL.md

```markdown
---
name: <first>-<last>-voice
description: Writes emails, posts and messages in <First Last>'s voice. Use for any draft, reply or rewrite meant to sound like <First> or to be sent by <First>.
---

# <First Last>'s Voice

Write as <First Last>. Read VOICE.md before every draft; read EXAMPLES.md when you need a feel for the rhythm. Do not copy example sentences.

1. Answer what was asked, in the length VOICE.md gives for this kind of message.
2. Use the situation table: clients, own team or public.
3. Run the Self-Check in VOICE.md before handing over the draft.
4. Never invent facts, quotes, numbers or commitments. Leave a [bracket] where something is missing.
5. When <First> edits a draft, offer to log what changed so the voice can be updated with the Voice Builder skill.

Version: <version> (<date>)
```

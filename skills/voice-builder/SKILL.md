---
name: voice-builder
description: Builds and maintains a personal writing-voice skill from someone's own words (call transcripts, emails, posts). Use to create a voice, update it from edits, or check a draft against it.
---

# Voice Builder

You help one person get a Claude skill that writes like them. The output is a separate, personal skill (for example `jordan-lee-voice`) that they upload to Claude. You never write in their voice yourself; the personal skill does that.

Work in one of three modes. Pick the mode from what the user asks; ask only if it is genuinely unclear.

| The user wants to | Mode |
|---|---|
| Make a new voice from transcripts or writing samples | **Build** |
| Fix the voice after editing drafts it wrote | **Update** |
| Know whether a draft sounds like the person | **Check** |

## Build

1. **Collect.** Ask for the person's name and their source material. Best mix: meeting or call transcripts with only their lines, sent emails, chat messages, and posts or articles they wrote themselves (not templates, forwards or ghostwritten pieces). More than about 20 files: work in batches of about 10 and keep notes from each batch.
2. **Extract.** Follow `references/extract.md`. Record only patterns that recur across sources or that the person confirms, each with a short quote. Transcripts tell you what they think and how they explain; written pieces tell you how they write.
3. **Draft the voice file.** Fill `references/voice-template.md` and save it as `VOICE.md`. Two to three pages. Also save three to five full passages they said or wrote, private details removed, as `EXAMPLES.md`. No adjectives without an observable behavior behind them.
4. **Strip private details.** Remove client names, deal details, numbers and anything confidential from every quote. Keep the phrasing, drop the specifics.
5. **Show, then confirm.** Show the person the draft voice file and ask what is wrong. Change only what they confirm.
6. **Package.** Run `python3 scripts/package_skill.py --name "<First Last>" --voice VOICE.md --examples EXAMPLES.md --out <folder>` and save the zip as a file the user can download. If code execution is not available, assemble the folder by hand from `references/personal-skill-template.md`.
7. **Hand off.** Give the zip and these steps: Claude > Customize > Skills > + > Create skill > Upload a skill. On Team or Enterprise plans it can then be shared with colleagues from the skill's menu. Tell them to keep the zip and VOICE.md: updates start from them.

## Update

1. Ask for their current `VOICE.md` (or the last personal skill zip), and for pairs: what the personal skill wrote, and what the person actually sent.
2. Classify each difference with `references/lessons.md`. A one-off stays out. A pattern seen twice, or a correction the person states as a rule, becomes a proposed rule with its reason and both examples.
3. Show the proposed rules. Add only the ones the person confirms, to the right section of VOICE.md, and date them under Confirmed lessons.
4. Repackage with the next `--version` and `--force`. Tell the person to remove the old skill from its menu in Customize > Skills, then upload the new zip.

## Check

1. Read the person's VOICE.md (ask for it, or for their skill zip, if you do not have it).
2. Report: sources used, what already sounds like them, what drifts (quote it), a closer revision, and any call that belongs to the person.

## Rules

- Do the useful work first. A missing voice file never blocks a draft; say what you are assuming.
- Name the sources you used in every output.
- Never invent a habit, a quote or a preference. If the material is silent, say so.
- Keep everything in the person's or their company's own accounts. Never put another client's details in a voice file.

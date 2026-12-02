# Voice Skill Kit

Build a Claude skill that writes like a specific person, from their own words.

You install one skill, **Voice Builder**. It reads someone's call transcripts and writing, drafts a short voice file with them, and packages a personal skill (for example `jordan-lee-voice`) that they upload to Claude. From then on, they ask Claude for a draft and it comes out in their voice. When they edit those drafts, Voice Builder turns the repeated edits into new rules.

## How It Works

1. **Collect** a few months of the person's own words (see [Best Sources](#best-sources)).
2. **Build.** Ask Claude: "Use Voice Builder to build a voice for [name]," and upload the files. It works in batches, keeps only habits that recur, and asks the person to confirm the draft.
3. **Upload** the personal skill zip it produces: Claude > Customize > Skills > + > Create skill > Upload a skill. Keep the zip and VOICE.md; updates start from them.
4. **Use it.** The person asks for drafts as usual. The skill loads when the request fits.
5. **Update.** Every so often, give Voice Builder the current VOICE.md, a few drafts and what was actually sent. It proposes rules from repeated edits, adds the ones the person confirms, and repackages. Remove the old skill, then upload the new zip.

## Best Sources

Aim for a mix: spoken sources show how someone thinks and explains, written ones show how their writing reads.

| Source | Why it helps | Tip |
|---|---|---|
| Meeting and call transcripts | How they explain, argue and react, in volume | Keep only their lines; notetakers like Zoom, Teams, Google Meet and HubSpot usually label speakers |
| Sent emails | Their real written rhythm: length, openers, sign-offs | Use emails they wrote themselves, not templates or forwards |
| Chat messages (Slack, Teams) | Their short, casual register | A few weeks is plenty |
| LinkedIn posts, articles, bylines | Their public voice and opinions | Use only what they wrote, not ghostwritten pieces |
| Talks, podcasts, webinars | How they tell stories to an audience | Transcribe them and keep only their lines |

A few months of transcripts plus 10 to 20 written pieces is a strong start. Remove anything confidential before uploading.

## Install

**Claude (web and desktop):** download [voice-builder.zip](https://github.com/welaunch-us/voice-skill-kit/releases/latest/download/voice-builder.zip), then Customize > Skills > + > Create skill > Upload a skill. Skills need "Code execution and file creation" turned on in Settings > Capabilities (called "Create and edit files" in the newer layout). On Team and Enterprise plans, an owner may need to allow user-created skills, and a skill can be shared with colleagues from its menu.

**Claude Code:**

```
/plugin marketplace add welaunch-us/voice-skill-kit
/plugin install voice-skill-kit@voice-skill-kit
```

## What's Inside

```
skills/voice-builder/
├── SKILL.md                         # the three modes: Build, Update, Check
├── references/
│   ├── extract.md                   # what to measure, the evidence rule, a batch prompt
│   ├── voice-template.md            # the voice file the personal skill reads
│   ├── lessons.md                   # how edits become rules
│   └── personal-skill-template.md   # the personal skill's layout
└── scripts/package_skill.py         # builds <first>-<last>-voice.zip
```

## Principles

- **Measure, don't describe.** "Emails run about 40 words" gives Claude a target. "Concise" does not.
- **Real examples beat adjectives.** Every rule carries a short quote.
- **Spoken is not written.** Transcripts show what someone thinks and how they explain; their writing shows how it reads.
- **Only confirmed lessons are saved.** One-off edits stay out; repeated ones become rules once the person agrees.
- **Private details stay out.** Client names, deal details and numbers are removed from every quote.

## Credits

Several ideas are adapted from Every's [Compound Writing](https://github.com/EveryInc/compound-writing): calibrating a voice as observable moves rather than adjectives, keeping only patterns that recur or are confirmed, saving the narrowest confirmed rule (and splitting mixed corrections), and the voice check report (sources, aligned, drift, closer revision, judgment call). This kit is written in our own words and adds a transcript workflow and a packaged personal skill.

Made by [WeLaunch](https://welaunch.us). MIT licensed.

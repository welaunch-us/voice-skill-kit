#!/usr/bin/env python3
"""Package a personal voice skill as a zip ready to upload to Claude.

Usage:
  python package_skill.py --name "Jordan Lee" --voice VOICE.md [--examples EXAMPLES.md] [--version 1.1] [--out .]

Writes <first>-<last>-voice.zip containing the folder <first>-<last>-voice/ with SKILL.md, VOICE.md and,
if given, EXAMPLES.md. Never overwrites an existing zip unless --force is passed.
"""
import argparse, re, sys, unicodedata, zipfile
from datetime import date
from pathlib import Path

HONORIFICS = {"dr", "mr", "mrs", "ms", "mx", "prof", "jr", "sr", "ii", "iii", "iv"}

SKILL = """---
name: {slug}
description: {description}
---

# {full}'s Voice

Write as {full}. Read VOICE.md before every draft;{examples_line} Do not copy example sentences.

1. Answer what was asked, in the length VOICE.md gives for this kind of message.
2. Use the situation table: clients, own team or public.
3. Run the Self-Check in VOICE.md before handing over the draft.
4. Never invent facts, quotes, numbers or commitments. Leave a [bracket] where something is missing.
5. When {first} edits a draft, offer to log what changed so the voice can be updated with the Voice Builder skill.

Version: {version} ({today})
"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help='Full name, e.g. "Jordan Lee"')
    ap.add_argument("--voice", required=True, type=Path)
    ap.add_argument("--examples", type=Path)
    ap.add_argument("--version", default="1.0")
    ap.add_argument("--out", default=".", type=Path)
    ap.add_argument("--slug", help="Skill name override, e.g. jordan-lee-voice")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    full = " ".join(a.name.split())
    words = [w for w in full.split(" ") if w.rstrip(".").lower() not in HONORIFICS]
    if not words:
        sys.exit(f"Give a real name, not only a title: {full!r}")
    first = words[0]
    if a.slug:
        slug = a.slug
    else:
        ascii_name = unicodedata.normalize("NFKD", " ".join(words[:1] + words[-1:] if len(words) > 1 else words))
        ascii_name = ascii_name.encode("ascii", "ignore").decode().lower()
        slug = re.sub(r"[^a-z0-9]+", "-", ascii_name).strip("-")
        slug = (slug + "-voice") if slug else ""
    if (not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug or "") or len(slug) > 64
            or "claude" in slug or "anthropic" in slug):
        sys.exit(f"Cannot build a valid skill name from {full!r}; pass --slug, e.g. --slug jordan-lee-voice "
                 "(lowercase letters, numbers and hyphens; no 'claude' or 'anthropic')")
    description = (f"Writes emails, posts and messages in {full}'s voice. "
                   f"Use for any draft, reply or rewrite meant to sound like {first} or to be sent by {first}.")
    if len(description) > 200:
        description = f"Writes in {full}'s voice. Use for drafts, replies or rewrites meant to sound like {first}."[:200]
    if not a.voice.is_file():
        sys.exit(f"Voice file not found: {a.voice}")
    if a.examples and not a.examples.is_file():
        sys.exit(f"Examples file not found: {a.examples}")

    out = a.out / f"{slug}.zip"
    if out.exists() and not a.force:
        sys.exit(f"{out} exists; pass --force to replace it")

    skill_md = SKILL.format(
        slug=slug, description=description, full=full, first=first, version=a.version,
        today=date.today().isoformat(),
        examples_line=" read EXAMPLES.md when you need a feel for the rhythm." if a.examples else "")
    a.out.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{slug}/SKILL.md", skill_md)
        z.write(a.voice, f"{slug}/VOICE.md")
        if a.examples:
            z.write(a.examples, f"{slug}/EXAMPLES.md")
    print(f"Wrote {out}")
    print("Upload it in Claude: Customize > Skills > + > Create skill > Upload a skill.")

if __name__ == "__main__":
    main()

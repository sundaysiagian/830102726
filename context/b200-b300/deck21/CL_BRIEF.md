# Brief: map every audit finding to draft 21 (change log)

An in-project AI reading; not an outside review. Write in English. Be honest.

Inputs (read-only):
- Digest(s) assigned to you: /tmp/work/digest/<file>.md . Each lists findings (ID, severity, slide, fix).
- Draft 8 slide text (the starting deck): /tmp/work/draft08.txt
- Draft 21 slide text incl. speaker notes ([NOTES]): /tmp/work/draft21.txt  (57 slides)
- Spec register and design data: /home/user/830102726/hardware/build/data.py
- Meeting notes 17 Dec: /tmp/work/meeting-notes.md

Draft numbering: audit 01 -> draft 9, 02 -> 10, 03a -> 11, 03b -> 12, 04 -> 13, 05 -> 14, 06 -> 15, 07 -> 16,
DesignForECE -> 17, Dieter -> 18, Lienig -> 19, Pedoman -> 20, Washington -> 21.

For EACH finding in your digest(s), decide one disposition by searching draft21.txt (grep) for the evidence:
- `implemented` — give draft-21 slide number(s) and a few words of what is there now.
- `earlier` — already satisfied in draft 8 (give draft-8 slide) and still true in draft 21.
- `different` — resolved another way; give the one-sentence reason (e.g. conflicts with meeting notes, another audit, or the 18 Dec decision to keep the near-ideal model / the title).
- `GAP` — not accommodated in draft 21. Say exactly what is missing and propose a concrete fix (slide number, text in Bahasa Indonesia if it is slide text).
Do not mark implemented unless you found the text. Quote 3–8 words of evidence.

Output: write /tmp/work/changelog/<digest-basename>.md with this exact shape:

## Draft <N>: audit <name> (<count> findings)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
...
**Gaps:** bullet list of GAP items with the proposed fix (or "none").

Then reply with: counts per disposition and the GAP list only (short). Do not edit any other file.

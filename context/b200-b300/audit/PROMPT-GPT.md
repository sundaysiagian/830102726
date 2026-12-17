# Task: revise the presentation slides and the talk script (naskah) for B200–B300, TA2627.01.038 · LNG Control, using 15 audits, ONE audit per reply

## Files I upload
1. **GPT-input.zip**. Unzip it first. It contains:
   - `AUDIT-BRIEF.md`: project, audience and house rules. Read it first.
   - `audits/01-…` to `audits/15-…`: 15 independent audits, one per source (supervisor feedback, Pedoman TA + Washington Accord, EdUnex PPA01–07 with lecture transcripts, the 2026 templates, Ford & Coulston, Dieter, Lienig & Bruemmer). Each one lists issues as CRITICAL / MAJOR / MINOR, gives the exact slide or section, and proposes a fix with Indonesian text. The files are ordered by impact.
   - `current/slides.md`: the text of the current 37 slides, with speaker notes.
   - `current/B200-…pdf` and `current/B300-…pdf`: the documents the slides present.
   - `current/naskah-presentasi-17des.tex` (+ .pdf): the current talk script.
   - `trace/`: B100 rev. 2 and the Monev slides, the source of the traceability chain.
   - `figures/`: a PNG of every diagram, plus their matplotlib sources (`draw.py`, `fig_*.py`, `calc.json`, `*.dot`).
2. **slides-awal.pptx**: the current deck exported to PowerPoint. Start from this file and keep its design.
3. **PPT Monev (draft 13).pptx**: the design reference (fonts, colours, tab bar, red marker, navy tables, "Sumber" footer).

## Context
The presentation is today at 10:00 WIB to the supervisors Pak Nur Ahmadi and Pak Anggera Bayuwindra. They question the team from what is written on the slides, not from what the speaker says. Every sentence on a slide must be defensible from its own text. It must also be traceable along the chain Monev problem/objective/need (P/O/N) → B200 specification (SP) → B300 module → test.

## Procedure (strict)
- Work through the audits in file order, 01 → 15, **one audit per reply**.
- In each round:
  1. Read that audit. Apply every CRITICAL and MAJOR item that concerns the slides or the naskah. Apply MINOR items when they are cheap.
     - If an item only changes B200/B300 text, do not apply it; record it in step 4.
     - If an item conflicts with an earlier round or with a house rule, keep the earlier or rule-compliant version and give the reason in one line.
  2. Update the deck. Edit the current PPTX and keep its design.
     - Keep the slide count close to 37. Prefer editing an existing slide; add a slide only for a CRITICAL item.
     - Put extra detail in backup slides after "Kesimpulan".
  3. Update the naskah in Bahasa Indonesia, slide by slide:
     - what to say, about 45–60 s per slide;
     - "Kemungkinan pertanyaan dan jawaban" for that slide.
  4. Append to `perubahan-dokumen.md` every change B200/B300 need so that they agree with the slides: section, old text → new text.
  5. Output the files, **overwriting the previous version every round under the same names**:
     - `slides-B200-B300.pptx`, plus `slides-B200-B300.pdf` if you can render it;
     - `naskah-presentasi.docx` and `naskah-presentasi.md`;
     - `perubahan-dokumen.md`.

     Then write a changelog of at most 10 lines: the audit id, the item IDs applied, and the items skipped with their reasons.
  6. Stop and wait until I type **"lanjut"**.

## Rules
- Never change model numbers. Every number comes from B200, B300 or the audits. If a fix needs a number that is not there, mark it [ASUMSI] or leave the item in the log.
- Slide text is in Bahasa Indonesia: plain, no calque (no word-by-word translation from English), each term defined where it first appears.
- Every number carries its source [n]. Keep the reference numbering [1]–[42] and add new references at the end of the reference list.
- Do not mention AI or software assistants anywhere.
- Do not reproduce or reconstruct the restricted Statoil P&ID.
- Write each slide as the current state. Do not frame it as "direvisi" or "diperbaiki"; slide 5 alone lists changes since Monev.
- Keep the label at the top left of each slide that names its B200/B300 subsection.
- Figures: when an audit requires a diagram change (for example solution-neutral level-0 labels, or M3.7 and I6 in the level-1 diagram and the DFD), edit and rerun the matplotlib source in `figures/` or redraw it in the same style, then insert the new PNG.
- Layout: the slide is 13.33 × 7.5 in. Titles are at least 28 pt, body text at least 14 pt, and nothing overflows its box.

## Round 0 (this reply)
Unzip the files, list what you found, and confirm that you can open and edit `slides-awal.pptx`. Then do audit 01 completely and output the files.

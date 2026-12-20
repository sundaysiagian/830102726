"""Checks every internal link in a built deck: target exists, chip code matches the target's label or title,
and every appendix slide is reached from at least one main slide. Usage: python3 checklinks.py deck.pptx"""
import sys, re
from pptx import Presentation
prs = Presentation(sys.argv[1]); S = list(prs.slides); pos = {s.slide_id: i + 1 for i, s in enumerate(S)}
EMU = 914400
def label(s):
    for sh in s.shapes:
        if sh.has_text_frame and abs(sh.left - 0.78 * EMU) < 2000 and abs(sh.top - 0.8 * EMU) < 2000: return sh.text_frame.text
    return ""
def title(s):
    return next((sh.text_frame.text for sh in s.shapes if sh.has_text_frame and sh.text_frame.text and sh.top < 1.6 * EMU and sh.text_frame.paragraphs[0].runs and sh.text_frame.paragraphs[0].runs[0].font.size and sh.text_frame.paragraphs[0].runs[0].font.size.pt >= 20), "")
idx = next(i for i, s in enumerate(S) if title(s).startswith("Daftar lampiran"))
main = set(range(1, idx + 1)); app = set(range(idx + 2, len(S) + 1))
reach = {}; err = 0; n = 0
for i, s in enumerate(S, 1):
    for sh in s.shapes:
        try: tgt = sh.click_action.target_slide
        except Exception: tgt = None
        if tgt is None: continue
        n += 1; j = pos[tgt.slide_id]; t = sh.text_frame.text if sh.has_text_frame else ""
        if i in main and sh.name.startswith("link "):
            if j not in app: print("ERR main chip to non-appendix", i, t, j); err += 1; continue
            reach.setdefault(j, []).append(i)
            code = t.split()[0]; lab = label(S[j - 1])
            ok = (code.startswith("C") and f"Cadangan {code} ·" in lab) or (len(code) == 1 and lab.startswith(f"Lampiran {code}"))
            m = re.match(r"([A-O]) (\d)/(\d)", t)
            if m: ok = lab.startswith(f"Lampiran {m.group(1)}") and f"({m.group(2)}/{m.group(3)})" in lab + title(S[j - 1])
            if not ok: print("ERR chip/target mismatch", i, repr(t), "->", j, repr(lab)); err += 1
        if re.match(r"← slide \d+$", t):
            k = int(t.split()[-1])
            if k != j or j not in main: print("ERR back link", i, t, j); err += 1
for j in sorted(app):
    if j not in reach: print("ERR appendix slide not linked from a main slide:", j, label(S[j - 1])); err += 1
print(f"{n} links, {len(app)} appendix slides, all reached: {len(reach) == len(app)}, errors: {err}")

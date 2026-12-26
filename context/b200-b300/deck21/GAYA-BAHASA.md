# Gaya bahasa deck B200–B300 (draf 25 dan seterusnya)

The standard: every sentence reads like a good Indonesian popular-science magazine (Intisari, National Geographic
Indonesia, Kompas Sains). A first-year undergrad can follow it in one pass, and a PhD finds nothing wrong in it. Bennaya
judges Indonesian better than any model does. When a phrase makes you slow down, pause or reread, rewrite it.

## Hard rules from Bennaya (they win over everything else, including the audit)
1. Write it in Indonesian from the start; never translate English word by word. No calques. Ask: "Would an
   Indonesian engineer say this out loud in a lab?" If not, rewrite it.
2. Don't use **langkah** in any sense. "12 langkah" → "12 tahap". A model time step → "Δt" or "periode hitung
   model" (for example "model dihitung tiap 10 ms"). A step test or step input → "uji step" or "perubahan setpoint
   (step)". "langkah berikut" → "rencana berikutnya". The DAC step size → "resolusi" or "perubahan terkecil".
3. **pemangku kepentingan** → **stakeholder**.
4. Don't use **mentah**. "Pernyataan pengguna (mentah)" → "Kutipan langsung pengguna".
5. Don't use **kesetiaan model**. Use "akurasi model" or "kemiripan model dengan kilang", whichever fits the sentence.
6. Don't use **Ulangan** for repeated runs. Use "Jumlah percobaan", or "diulang 3 kali" in a sentence.
7. Name sources neutrally:
   - WhatsApp, meetings, "catatan tim" and "team notes" → **Catatan bimbingan** (for example "Catatan bimbingan
     3 Okt. 2026").
   - "Pak Rahadian" and "Rahardian" → **Dosen Tim TA**.
   - "Surel/WhatsApp" as a channel: drop it, and just say the question was sent.
8. **Terpilih** (the selected option) is green (`OK`), never red.
9. On the title slide: "B200 dan B300" only. No draft number, and no long description under it.

## Glossary (chosen terms; use them the same way on every slide and in speaker notes)
Indonesian engineers keep common English technical nouns. Write the sentence in Indonesian and keep the noun the
way people actually say it in an ITB EE lab. Don't italicise.

| Avoid | Use |
|---|---|
| perangkat tertanam, papan tertanam | embedded board, or the module's name |
| papan kilang / papan pengendali | board model kilang (M2) / board pengendali (M3); after first use, "board kilang" / "board pengendali" |
| papan | board (a PCB stays "PCB") |
| optimasi daring / luring | optimasi online / offline (or "saat operasi") |
| sinyal nyata | sinyal fisik |
| perangkat (kendali) nyata | perangkat keras sungguhan, perangkat fisik |
| derau | noise |
| lewatan | overshoot |
| waktu tunak, galat tunak, tunak | settling time, steady-state error, steady state |
| galat | error (error ukur, error saluran); "kesalahan" is fine in a plain sentence |
| dasar (gugur) [Kano] | wajib (syarat gugur) |
| kinerja [Kano] | kinerja (one-dimensional) |
| kas ≤ Rp1,5 juta | anggaran tunai ≤ Rp1,5 juta |
| penganalisis logika | logic analyzer |
| medan wajib, medan | field wajib, kolom |
| bingkai (D1, ukur, rusak) | frame (frame D1, frame rusak) |
| tik 10 ms | tick 10 ms |
| hanyut | drift |
| uji rendam | burn-in test 24 jam |
| blok keandalan seri | diagram blok keandalan (seri) |
| biaya per unit (salinan) | biaya produksi per unit (replikasi) |
| PJ, Mg | PIC, Mgg |
| tampilan urai | exploded view |
| pelat depan | panel depan |
| kotak (enclosure) | enclosure on first use per slide, then "enclosure" or "casing" |
| kabel terpilin | kabel twisted pair |
| titik tanah (bintang), tanah, bidang tanah, jatuh tegangan tanah | star ground (grounding satu titik), ground, ground plane, drop tegangan ground |
| putus ×4 | kabel putus (open circuit) ×4 |
| katup macet | valve macet |
| gangguan sinyal (tangan) | injeksi gangguan manual |
| bias gagal-aman | bias fail-safe |
| resistor tarik ke 0 V | resistor pull-down |
| lembar data | datasheet |
| berkas | file |
| halaman ponsel | dashboard web di ponsel |
| tanpa embun | non-condensing |
| uji kepekaan | analisis sensitivitas |
| harga bayangan, tarif bayangan | shadow price, tarif asumsi |
| dana tak terduga | dana kontingensi |
| bukti konsep | Proof of Concept (PoC) |
| server awan | cloud server |
| kartu kendali | control chart |
| titik uji tersembunyi | test point tersembunyi di dalam (recessed) |
| salindia | slide |
| pindai (scan) | siklus scan (scan 100 ms) |
| lonjakan perintah AUTO↔MANUAL | lonjakan perintah (bump) saat pindah mode |
| preseden | contoh / rujukan |
| jumlah terburuk | jumlah kasus terburuk (worst case) |
| tidak didiskonto | tanpa diskonto (bukan NPV) |
| ΔT written as "AT" | ΔT |
| AI1–AI4 / AO1–AO2 | always capital I and capital O, never l, 1 or 0 |

## Sentence craft (humanizer-id, adapted)
- Cut light verbs: "melakukan pengukuran" → "mengukur"; "memberikan pengaruh" → "memengaruhi".
- No noun stacks of four or more words. Split them, or turn one noun into a verb.
- No "yang mana", "dalam rangka", or "hal tersebut". No "X, bukan Y" denials of things nobody claimed.
- Aim for 20 words or fewer per sentence on a slide. Keep one idea per line.
- Spell out an acronym on its first use in the deck (SOC, HIL, MFC, DCS, PoC); after that, use the short form.
- Units: a space between the number and the unit (10 ms, 30 W), a decimal comma (0,65), and no space before % in prose.
- Keep every number, spec ID (S01–S45), reference number [n], equation and variable name exactly as written.
  Language only: don't change facts, targets or claims. If a claim looks wrong, list it in your report and don't
  edit it.
- Speaker notes follow the same rules. They are spoken text for Bennaya and the team, so they can be more
  conversational.
- The text must still fit its box. If the Indonesian comes out longer, shorten it; don't shrink the font.

## Three readers
Before you finish a slide, read it three times:
1. As a first-year undergraduate: can I follow it without stopping?
2. As a final-year EE student: is every term the one my lecturers use?
3. As a PhD in process control: is it precise, and does it overclaim?

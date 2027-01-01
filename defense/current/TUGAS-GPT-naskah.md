# Task: make the spoken script sound natural

This rewrite is done: the script and the PDF guide in this folder carry the new wording. Use the brief again only for a further pass.

This is the brief for rewriting `naskah-presentasi.md`. Bennaya presents alone, in Bahasa Indonesia, to lecturers in Electrical Engineering at ITB. He is not at ease with how the current script sounds. The facts are right; the way it is said needs work.

## Read first, in this order

1. `defense/current/README.md`: the project, what is settled, and which files are current.
2. `defense/current/naskah-presentasi.md`: the script to rewrite. It is the text of the attached `Panduan-presentasi-D-Day.pdf`; use the PDF to see what he points at.
3. `defense/current/slides.md`: what is written on each slide. Slides 1–31 are the talk.
4. `context/gaya-bahasa.md`: his word choices for the slides. The same words apply in speech.
5. When a sentence is unclear: `defense/text/b100.md`, `b200.md`, `b300.md` (the signed documents) and `perbedaan-b100-b300.md`.
6. `komentar-teman.txt`: what another team was asked at its seminar.

## What to improve

- **Tone:** a final-year student explaining his own work calmly to his lecturers. Polite and direct, spoken, not read aloud. Use "kami" for the team. No slang, no speech-making, no sales language.
- **Sentences:** one idea each, short enough to say in one breath. Put the point first, then the reason.
- **Word choice:** words he would really say in an ITB lab. No translated English phrasing. Keep the usual technical terms in English (setpoint, board, noise, overshoot, error).
- **Flow:** each point should follow from the one before, and each closing line should give a reason to go to the next slide. Avoid opening every sentence with "Karena itu", "Jadi" or "Namun".
- **Clarity:** a lecturer who has never heard of the project must be able to follow. Explain a term in a few words the first time it is said.
- Do not read the slide aloud. Say what the slide means.

## What must not change

- Every number, unit, spec code, name, and the order of the pointing marks (4.1, 4.2, ...). They match the red boxes in the PDF.
- How strong a claim is. "Diharapkan", "hasil hitungan", "simulasi" and "belum diukur" stay in meaning. Nothing has been measured on the hardware yet.
- The problem statement in 4.1. It is formulation A and is read out as written on the slide.
- Direct quotations. The user's reply of 20 December in 13.4 supports the test bench and the plan. It is not an approval of each specification.
- SOC is not named before slide 7. The loss figures (0,65; 281,4; 417,2 USD per hour) are not named before slide 28.
- Slide 2: TRL 7 is the reference the user gave. Do not say that Equinor requires it in writing. The project aims at TRL 4 and is not for direct use at the plant.
- Slide 3: the user is "Pak Risvan", with a Ph.D. Do not call him a professor. The professor is Sigurd Skogestad.
- Slides 24–25: the PoC is a simulation. Say "simulasi", never "hasil ukur". The hardware tests start in B400.
- Slide 26: the team starts on 18 January, lectures start on 1 February. Monev B400 around the midterm week and EE Days in late June are estimates.
- SOC is the chosen method in B100 and the system under test in B200 and B300 (slide 8).

Words he does not use: langkah (use tahap or urutan), pemangku kepentingan (stakeholder), mentah, salindia (slide), derau (noise), galat (error), papan (board), tertanam, lewatan, tunak, daring, luring.

## Length

The script has 3.020 spoken words, about 28:20 of the 30 minutes. Keep the total between 2.700 and 3.050 words, and no slide more than 15% longer than it is now.

## How to work

1. First ask him to explain slide 4 and slide 8 in his own words, two or three sentences each, the way he would say it to a friend from the department. Match that voice.
2. Rewrite slides 1–4 only, and show them. Wait for his comment before continuing.
3. Then continue four slides at a time.
4. Return the result in the same Markdown format as `naskah-presentasi.md`, with the same codes, so the guide PDF can be rebuilt from it. Change the lines marked `>`; leave the pointing notes as they are. Rewrite the question-and-answer notes only when he asks.
5. After each part, list any sentence where the meaning may have shifted, and anything in the script that looks wrong. Do not correct facts silently.

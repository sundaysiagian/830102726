# CONTEXT.md: everything an agent needs to know about TA2627.01.038 "LNG Control"

Last full update: Tue 15 Dec 2026, 23:30 WIB (Claude, with Bennaya). **Read `LESSONS.md` first.** This
file replaces the old `HANDOFF.md` and `AGENTS.md` as the entry point; both are kept unchanged in
`context/history/` for their detail. Where this file and an older file disagree, this file wins.
Where this file and the supervisor's own words (`context/feedback/`) disagree, his words win.

**Since 18 Dec 2026 the product is a hardware-in-the-loop test bench, and B200 rev 003 and B300 rev 002 are
signed.** For the current state and the 4 January defense, read `defense/START-HERE.md`; it wins over §1–§14
here on the product, the documents and the numbers.

Contents:
- §1 Project and people
- §2 Calendar and deliverables
- §3 Goal and success measure
- §4 What the supervisors said
- §5 Method
- §6 Plant and model boundary
- §7 Equipment list
- §8 Thermodynamics
- §9 Compositions and ratio control
- §10 Objective and constraints
- §11 Code base
- §12 Working and writing rules
- §13 Documents (B100, B200, B300)
- §14 Open questions
- §15 Plan, 15–17 Dec
- §16 File map

---

## 1. Project and people

- **Title.**
  - Indonesian: *Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran*.
  - English: control variables for optimal operation of a mixed fluid cascade LNG plant.
  - Code: **TA2627.01.038**. Short name: "LNG Control".
- **Course.** ITB, School of Electrical Engineering and Informatics (STEI), Electrical Engineering
  final-year capstone: EL4090 (proposal semester; W1 = 24 Aug 2026, to confirm), then EL4091
  (W1 = 18 Jan 2027, to confirm).
- **Plant.** Hammerfest LNG (Snøhvit, Melkøya, Norway), **System 25** = liquefaction, Statoil–Linde
  **mixed fluid cascade (MFC)** with three refrigerant cycles: precooling (PR), liquefaction (LR),
  subcooling (SR).
- **Team of two.**
  - **Bennaya Jonathan Raja Partogi Siagian**, NIM 13223099 ("Bennaya", "Ben"; GitHub `sundaysiagian`;
    commit email `sundaisy742753@gmail.com`): control, optimisation, SOC. Owner of this repo.
  - **Gregorius Yoga Robianto**, NIM 13223010 ("Yoga", "Agoy" in the chat): process side.
- **Supervisors** (WhatsApp group "TA262701038 LNG Control", `context/feedback/whatsapp-group-chat.txt`):
  - **Pak Risvan Dirza, Ph.D.** (Equinor): industrial supervisor and the technical authority on
    method and plant. Busy; answers in short WhatsApp messages; reviews through the website link and
    meetings. Wants goal → problem → method → result, graphs over tables, physics understood. He is
    highly critical and has praised one piece of work: equipment 1, on 4 Dec.
  - **Pak Nur Ahmadi, Ph.D.** and **Pak Anggera Bayuwindra, Ph.D.** ("Pak Bayu"): ITB pembimbing.
    Pak Bayu prefers daytime meetings and handles course rules: B100/B200 content, the funding form
    (≤ Rp500 rb per person).
  - **Pak Rahmat**: Monev evaluator (from the TA lecturer team, not the supervisors).
- **Social-media rule** (Pak Risvan, 25 Sep): the team may say he works at Equinor, but must not say
  the project solves Equinor's problems. Results are assessed against Equinor's Technology Readiness
  Level; TRL 7 is the bar for such statements.

## 2. Calendar and deliverables

| Date | Event |
|---|---|
| 9 Sep | Group created; first meeting 15 Sep |
| 2 Oct | Supervision; **3 Oct Pak Risvan writes the goal (§3)** |
| 26 Oct | B100 validation meeting |
| 29 Oct | **Monev with Pak Rahmat** (reminders in §4) |
| 30 Oct | **B100 rev 2 submitted**, signed (`submissions/b100-002.pdf`; Monev slides `submissions/b100-monev-slides.pdf`) |
| 13–14 Nov | Progress review (Pak Risvan's 14 Nov questions, §4) |
| 27 Nov | Progress report: P&ID and model corrections (§4) |
| 28 Nov | Pak Risvan's answers, the 12 steps, Peng-Robinson |
| 4 Dec | Equipment 1 presented; **"super satisfied"** |
| 8 Dec | Ratio control goes inside the relevant subsystem |
| 14 Dec | Meetings agreed: **Thu 17 Dec 10:00–11:00 WIB online with Pak Bayu and Pak Nur** (link sent by email). Pak Risvan separately, later (Pak Nur's suggestion). |
| this week | **B200–B300 documents are the "target pengumpulan akhir minggu ini"** |

- B200 rev 001 was submitted earlier on the rejected scenario method. It was deleted from the tree
  on 15 Dec and is still in git at commit `7fa383f`.
- Thursday 17 Dec: Bennaya presents **the document only, no slides**, and keeps the HIL framing (§13).

## 3. Goal and success measure

Pak Risvan, 3 Oct 2026, verbatim (chat lines 178–197):

> Studi SOC LNG 3 cycle sudah ada tapi asumsinya masih dengan komposisi refrigerant yang konstan -
> Studi ini belum realistis karena keuntungan MFC justru pada flexibilitas untuk mengontrol komposisi
> refrigerantnya.
> Solusi yang paling obvious secara teoretis adalah dengan menggunakan RTO. Tapi, in practice
> komputasinya bisa berminggu2 atau bahkan tidak bisa sama sekali karena kurangnya sensor secara
> praktis di lapangan.
> Jadi, pertanyaan umumnya adalah bagaimana mengoptimalkan kilang LNG 3 cycles tanpa menggunakan RTO.
> Salah satu solusinya adalah dengan SOC. Untuk SOC, sub questionnnya adalah apa optimal controlled
> variablenya? Kalau ada solusi lain? Boleh juga diexplore.
> Bagaimana mengukur kesuksessannya? Pendekatan dengan loss yang paling sedikit adalah pendekatan
> terbaik. Loss dari mana? Loss Dari performs optimal. Bagaimana mencari performa optimal?
> Definisikan fungsi objektifnya / Definisikan constraintnya / Definisikan decision variables /
> Run IPOPT solver.
> Langkah teknis terdekat pertama yang perlu dibuat adalah membuat dan memastikan model LNG stabil.

**The thesis in one paragraph.** Jensen & Skogestad (2006) did SOC for a three-cycle MFC with the
refrigerant compositions fixed. Here the compositions are operating variables. The plant moves them
through three ratio controls: FF-1 at the liquefaction SWHE, FF-2 at the subcooling SWHE, and FF-3
"from System 27" on the precooling line. The question is which controlled variables (CVs), held at
constant setpoints, keep the plant near its true optimum without online RTO. Success is measured by
loss against the re-optimised plant over the disturbance set, in USD/h. The other changes from J&S
2006 (Hammerfest scale, motor limits, seawater range, fuel + CO2 objective) are secondary. **The
composition is the edge** (Bennaya, 15 Dec).

## 4. What the supervisors said (chronological; verbatim sources in `context/feedback/`)

- **9 Sep** (Pak Risvan): before problem formulation, show (1) understanding of the method and its
  terms; (2) the case: thermodynamics first, then the liquefaction processes.
- **15 Sep**: "Untuk pemodelan, saya biasa pake Matlab/Python - Casadi." He shared Verheyleweghen's
  MSc (2015) with its code: https://jaschke.folk.ntnu.no/Masters/MasterTheses/2015/Verheyleweghen/
  ("tetap perlu penyesuaian karena topiknya untuk two cycle").
- **Supervision 1, Sep** (`bimbingan-1-notes.txt`):
  - understand why three stages (no single cycle reaches −162 °C) and the limits of each cycle;
  - **model first, then choose CVs**;
  - start with one cycle (compressor, cooling, JT/expander), then two, then three, based on
    Verheyleweghen & Jäschke's simple model;
  - objective: LNG valued at 9 USD/MMBtu, cost mainly compressor energy;
  - keywords: objective function, estimator, controllability, observability, Skogestad's
    *Multivariable Feedback Control*.
- **25 Sep**: social-media rule and TRL 7 (§1).
- **3 Oct**: the goal (§3).
- **Before 27 Nov**, notes from a review (`2026-11-earlier-risvan-notes.md`):
  - Show the goal first; the goal is the definition of the objective function.
  - Energy: compressors run on electricity from on-site gas-turbine generators that burn the plant's
    own gas, at 9 USD/MMBtu. Show the MW → MMBtu conversion. Add a CO2 penalty. Grid power from the
    mainland is zero at first.
  - Flowsheet:
    - In practice part of the feed gas is used for precooling, liquefaction and subcooling make-up
      (J&S has one feed line).
    - Heavy-hydrocarbon removal is not in scope.
    - Colours: blue = precooling, red = subcooling, purple = liquefaction.
    - Feed composition changes after the liquefaction exchanger.
    - "ada ratio controller yang memisahkan gas ini".
  - Model: continuous, not discrete. Map it with a green/red contour map to see local vs global
    optima. Use CasADi + IPOPT and check the initial conditions.
  - Scenario-based methods do not find the global optimum. "Kenapa ga dibuat equation dan diput
    sebagai constraint?": equations go into the optimiser as constraints.
  - "untuk standar pake 0.1 aja dulu" (meaning unclear, §14).
  - Understand optimisation formulation, SOC and RTO. Present goal → problem → method → result;
    graphs over tables.
  - Explain each equipment's purpose and its input/output consequences: phase at every line, when a
    phase changes and at what temperature, physical limits (compressors). "Ketika komposisnya
    berubah karena adjustment ratio control, komposisi fasanya berubah juga, limitnya berubah juga."
- **29 Oct, Monev** (Pak Rahmat, summarised by Bennaya):
  - not only steady state: changing composition takes time and changes the thermodynamics, so the
    transition must be safe;
  - the cheapest optimum is not always the safest: keep a safety margin, especially against liquid
    entering a compressor;
  - optimisation may fail or take variable time, so provide a fallback (return to the last setting);
  - sensor noise and delay: keep a ±5 % measurement margin;
  - auto → operator take-over must be bumpless;
  - the solution's cons were missing;
  - justify that the savings are real.
- **29 Oct, Pak Risvan's reply**:
  - dynamic operation is manual in practice; consider the dynamics;
  - the optimum is usually at constraints;
  - basic control (bottom layer, safety and stability) is local, low in delay and noise, and
    calibrated routinely;
  - **SOC is computed once at the start, or at most yearly**;
  - RTO and gradient estimation are risky; data-driven estimation could be tried, or SOC with a
    small but practical loss;
  - "Safety margin bisa diminimalisir dengan MPC instead of PID. **Back off 5% itu, sangat costly**,
    apalagi kalau di active constraint";
  - switching: anti-windup.
- **29 Oct**: for B100 he asked for:
  - the modelled flowsheet;
  - the 11 scenarios and why;
  - profit, revenue and operating-cost tables per scenario.

  The users of the system: "b) Pak Risvan beserta operator dan engineer lain apabila sistem kami
  sudah mencapai TKT yang memadai".
- **14 Nov**:
  - "Operational cost = listrik yang dipakai dikonversi ke satuan mmbtu. Listrik ini diproduksi dari
    gas turbine generator. Artinya, Akan mengurangi produksi. Jadi, electrical price tidak perlu jadi
    konstanta tambahan."
  - "apakah sudah coba dimapping dengan berbagai kombinasi MVs? Jangan2 ini bukan dititik optimal.
    Titik initialnya akan menentukan jatuhnya di titik lokal optimal terdekat."
  - "Kita juga perlu review parameter dan constraint dari setiap equipment, untuk memastikan apakah
    angkanya realistis secara praktis."
  - **"Bagaimana melakukan optimasi komposisi kalau ratio kontrolnya belum ditentukan?"**
- **27 Nov, progress report** (`2026-11-27-risvan-progress-report.md`, how it was read:
  `context/spec-2026-11-27.md`):
  - Take out the scrub column and the nitrogen removal column; the product is what leaves
    subcooling.
  - The mathematical model has **two heat exchangers with three streams**.
  - Separation by **flash separators** (vapour/liquid split, where each goes), with a note that no
    vapour goes where it must not.
  - Light gas goes into subcooling; red = SR.
  - **Three ratio controls**. Verbatim: "ada ratio controlnya disitu, berapa banyak flow dari
    subcooling berapa banyak flow dari natural gas harus ada rationya ada ratio control disitu.
    Dibuat ratio control dengan buka tutup valve, banyak designnya, ada yg designnya yg dijaga 50-50,
    biasanya valvenya satu flow". Also "satu lg dari system 27 di precooling line", "bukan 'PR from
    system 27', tp 'from system 27'", and in its own colour "karena dia component yg lain, komposisi
    yg berbeda drpd precooling. Dibuat ratio control designnya disini".
  - **Per equipment**: numbers in and out, equations and parameters, what happens inside, whether
    the numbers are realistic. Pressure, temperature and heat mapping. "Buka librarynya dan pastiin
    kt bener bener tau apa yg kt pake." "Masukin ke pnid-nya semua variabel kontrolnya Skogestad."
  - **Static model** for understanding and for optimisation (ṁ accumulation = 0). A dynamic model
    only for PID tuning.
- **28 Nov, WhatsApp**:
  - (1) Product = liquid leaving the subcooling SWHE at −155 °C, high pressure, N2 still in it: "Ya".
  - (2) The two SWHEs are modelled separately; NG, LR and SR are the three streams cooled in the
    liquefaction SWHE: "Ya".
  - (3) "System 27 adalah Nitrogen Removal. Artinya, flow dari system 27 adalah product liquifikasi
    tanpa nitrogen."
  - (4) Where excess refrigerant leaves after make-up: "Betul, kita perlu identifikasi outletnya."
  - (5) "0.1": "Kita bicara optimizer yang mana ya?"
  - (6) Plant data: "Ada. Saran saya, pahami dulu prosesnya. Udah ulik codingnya Adrian
    Verheylewegen...? Kalau saya langsung pakai parameter aktual biasanya nggak jalan. Mulai dengan
    yang jalan dulu lalu dinaikkin pelan2 ke yang aktual."
  - "**Setiap equipment per ID/tag nya.**"
  - The **12 steps** (§5), first for the seawater cooler: "Tolong diminimalisir penggunakan chat gpt
    dan sejenisnya sebelum memahami konsepnya. Chat gpt itu garbage in - garbage out."
  - "Yang biasa digunakan Peng-Robinson. Sepengetahuan saya SRK itu kurang akurat untuk fluida
    package nya. Kalau ada reasoning yang kuat memilih SRK atas Peng-Robinson, saya tertarik untuk
    memahami lebih jauh?"
- **4 Dec, equipment 1 (seawater cooler), "super satisfied"** (`2026-12-04-risvan-feedback.md`):
  - The MV is often the feed gas flow.
  - **Seawater is a disturbance** (it cannot be controlled).
  - Contour map against T_so, with C1, C2, C3 (and C4) on one cost-function graph.
  - The gas temperature into liquefaction controls the flow to the seawater cooler. Adjust the
    scenario.
  - After comparing the solver with SOC, the solver is not needed online.
  - Nearly always constrained optimisation. **PID on the active constraints gives optimal
    performance.** SOC loss under small disturbances is predictable.
  - Steady state now; later a simple dynamic model (mass balance, lag). Tuning: SIMC, SIMC rules,
    Ziegler–Nichols.
  - Next equipment: the complex double-stage HX.
  - **Combining two systems**: "Kalau dua sistem, biar bisa ditambahin, harus linear. Kalau
    variablenya udah diturunin ga ilang, dilihat cost function pertama plus kedua, ada ngga variabel
    yg kedua masuk ke sistem pertama? Kalau ga ilang, berarti bikin cost function baru."
- **8 Dec**: Bennaya wrote that the team models per equipment, merging more than one equipment into a
  subsystem when the cost function is not linear, and asked when the ratio controls come in. Pak
  Risvan: "**Iya, nanti ratio kontrolnya dimasukkan sebagai bagian dari subsistem yang relevan.**"

## 5. Method

**Pak Risvan's 12 steps** (verbatim, 28 Nov), applied to every equipment by ID/tag:
1. Informasi input (pressure, temperature, flow, composition)
2. Informasi output (pressure, temperature, flow, composition)
3. Model [of the equipment]
4. Identifikasi disturbance variable
5. Identifikasi manipulated variable
6. Identifikasi controlled variable
7. Buat fungsi objektifnya
8. Definisikan constraintnya
9. Buat contour map dari solusinya
10. Gunakan IPOPT untuk mendapatkan solusi optimalnya
11. Verifikasi hasilnya dengan contour map
12. Lalu, tes metode SOC

**What "full 12 steps" means** (the reference is `equipment/01-seawater-cooler/`):
- code for each step and its results (JSON);
- figures: step-3 composite or profile, step-9 contour against the main CV with every constraint
  line on one cost graph, cost vs CV, dynamics;
- IPOPT checked against a grid and multistart;
- SOC with back-off;
- a simple dynamic model with SIMC vs ZN tuning;
- a clean PDF and a guide PDF ("panduan", red boxes marking the presentation order), and a
  presentation script;
- each document ends with "Ringkasan angka dan asumsi" (§12).

**Scope per unit** (Bennaya, 15 Dec):
- **Full 12 steps** for every unit or subsystem where cost is a concern (it has an MV that moves
  the cost).
- **Steps 1–3 plus checks** for the others (drums, separators, mixing point, accumulator): inputs,
  outputs, model, balance closure, phase checks (no vapour into a valve or liquid line, no liquid
  into a compressor).

**Unit cards per position.** Every position on the P&ID gets its own card: its own streams in and
out with numbers, its own parameters with sources, its own constraints and checks. One template per
equipment type is not enough; the website does that today (§7).

**Combining into the plant cost**:
- The plant cost is J = Σ unit costs only where the units separate: given the interface values, the
  second unit's variables do not enter the first.
- Where they do not separate, the units are merged into a subsystem with its own cost function.
- Earlier examples:
  - NG1A + NG1B were merged (equipment 02), because both boil the same PR into one compressor train.
  - NG2 and NG3 were kept separate (separate refrigerants and trains), coupled through a downstream
    price on the interface temperature.
- The ratio controls belong to the subsystem of the loop they feed (8 Dec).
- The whole-plant model v10 is the check that the sum reproduces the plant.

**Composition** (the realigned core; research note `context/research/2026-12-15-composition-research.md`):
- Composition is a slow layer (hours to days, through make-up and bleed) above the fast SOC layer
  (minutes: active constraints plus the free DOF at fixed composition). Primary source: Jensen &
  Skogestad 2009.
- Parametrise each loop's composition by its make-up direction(s): x = x0 + Σk θk (zk − x0),
  θk ≥ 0, one scalar per ratio control. Do not free all 9 mole fractions.
- Candidate CVs for the slow layer are compared by brute-force loss: constant make-up ratio,
  analyser key ratios, suction pressure, warm-end ΔT, flow ratios, linear combinations.

**Other method rules**:
- Static (steady-state) model for understanding and optimisation. Dynamics only for PID tuning:
  simple mass and energy balances with lags, SIMC vs ZN.
- Equation-oriented: equations are constraints in CasADi + IPOPT. Verify with contour maps, grids
  and multistart, because local optima exist.
- Seawater is a disturbance.
- SOC noise must be comparable with Verheyleweghen & Jäschke: flow 1 %, temperature 1 °C, low-side
  pressure 0.2 bar, high-side pressure 1 bar.
- SOC uses the exact local method, c = Hy (Alstad et al. 2009). Active-constraint regions use
  selectors (Jacobsen & Skogestad 2011).
- Way of working (28 Nov): start from a model that runs (Verheyleweghen 2015, ported in
  `optim/vh2015/`), then move toward plant values by continuation.
- **Method chain already passed**: VH2015 reproduced (COP 1.341870 vs 1.342) → J&S 2006 benchmark
  (site model 10.860 vs 10.896 MW; re-optimised with area limits 10.796 MW) → Hammerfest scale (v10).

## 6. Plant and model boundary

- **Model boundary** (27–28 Nov, confirmed):
  - feed gas seawater cooler → NG precooler and refrigerant precooler (plate-fin, PR boiling at MP
    and LP) → liquefaction SWHE (NG2; tubes NG, LR, SR; LR boils in the shell) → subcooling SWHE
    (NG3; tubes NG, SR; SR boils in the shell) → **LNG product at about −155 °C, high pressure,
    N2 still in it**;
  - scrub column, NRU (System 27), end flash, LNG expander and storage are outside the model;
  - System 27 appears only as the make-up source for FF-3.
- **Power**: compressors are electric. Power comes from the power island (5 × GE LM6000, burning
  plant gas), outside System 25; it enters the model only as fuel for the compressor power demand.
- **Public plant facts** (sources in the research note and `context/papers/hammerfest-plant-sources.md`):
  - 4.3 Mtpa design;
  - 127 MW compressor power;
  - refrigeration motors 2 × 65 + 32 MW (plus 16 MW for the NRU);
  - precooling to −50 °C, liquefaction to −80 °C, subcooling to −155 °C, SWHEs at about 60 bar;
  - seawater intake from 80 m at about 5 °C;
  - liquefaction SWHE 22 m high, subcooling SWHE 27 m, both about 5 m in diameter.
- **Not public**: refrigerant compositions, make-up tie-ins, exchanger areas, compressor maps.
  These come from the literature or are [ASUMSI].
- **Stream data from Statoil via Jensen (2003)**, NTNU MSc (`context/papers/jensen-2003-thesis.md`):
  - feed 627 101 kg/h, z N2/C1/C2/C3 = 0.0181/0.9462/0.0280/0.0077;
  - precooling stream table (Table E.5, stops at NG1B);
  - PR 8.7/3.3 bar;
  - refrigerant compositions (§9).
- **The P&ID** on the site (`src/pid.js`) is the team's redraw of a restricted Statoil drawing,
  reviewed and corrected by Pak Risvan (27 Nov). It is the ground truth for topology. **Do not look
  for or reconstruct the original.** If a stream you need is not on it, say so; do not invent it.

## 7. Equipment list (the website P&ID, `src/pid.js`)

The P&ID holds 46 elements:
- **35 process units**;
- 3 electric motors;
- 3 ratio-control loops (each a controller and one valve);
- the model boundary;
- the power island.

The site's flowsheet (`src/flowsheet.js`) lumps some positions: four thermosiphon drums into two,
four level valves into two, the two PR condenser coolers into one. Model v10 lumps further
(sections). Phase 2 gives every position its own card.

| # | P&ID id | Unit | Site flowsheet id | v10 element | Plant tag (public sources) | Scope | Existing work |
|---|---|---|---|---|---|---|---|
| 1 | feed-sw | Feed-gas seawater cooler | (feed → ng1) | upstream of v10 (feed enters at 12 °C) | — | full 12 | **equipment/01** (v3, approved 4 Dec) |
| 2 | pc-ng | NG precooler, plate-fin, PR at MP and LP | NG precooler MP/LP cores | NGPC-MP, NGPC-LP | (NG1A/NG1B in J&S) | full 12 (subsystem PR) | **equipment/02** (merged with 3) |
| 3 | pc-ref | Refrigerant precooler, plate-fin (cools LR, SR, PR liquid) | refrigerant precooler MP/LP cores | RPC-MP, RPC-LP | — | full 12 (subsystem PR) | **equipment/02** |
| 4–7 | td1–td4 | PR thermosiphon drums (MP/LP at each precooler) | drMP, drLP | PR flash at Pm, Pl | — | 1–3 + checks | — |
| 8–11 | lv1–lv4 | PR level-control valves acting as JT valves (MP/LP at each precooler) | lvMP, lvLP | valves pr1, pr2 | — | full 12 (MVs) | v10/docs/08 (generic) |
| 12 | pr-acc | PR accumulator (condensed PR) | acc | — | — | 1–3 + checks | — |
| 13–14 | pr-aux1, pr-aux2 | PR flash drums with side exchanger (**function to confirm**) | not modelled | — | — | open | — |
| 15 | pr-c1 | PR desuperheater/condenser, seawater (1) | swPR (two in series) | PR condenser (pr.cond) | — | full 12 | v10/docs/06 (generic) |
| 16 | pr-c2 | PR condenser, seawater (2) | swPR | PR condenser | — | full 12 | v10/docs/06 |
| 17 | pr-sd-mp | PR suction drum, MP | sdMP | — | — | 1–3 + checks | — |
| 18 | pr-sd-lp | PR suction drum, LP | sdLP | — | — | 1–3 + checks | — |
| 19 | pr-k1 | PR compressor, LP casing | (compDef) | PR1 | — | full 12 | v10/docs/07 (generic) |
| 20 | pr-k2 | PR compressor, MP/HP casing (LP discharge + MP vapour) | (compDef), mixPR | PR2 | — | full 12 | v10/docs/07 |
| 21 | lr-k | LR compressor | (compDef) | LR | — | full 12 | v10/docs/07 |
| 22 | lr-c | LR seawater cooler | swLR | — | — | full 12 | v10/docs/06 |
| 23 | lr-sd | LR suction drum | sdLR | — | — | 1–3 + checks | — |
| 24 | lchx | Liquefaction SWHE (tubes NG, LR, SR; LR boiling in the shell) | LCHX | LCHX | 25-HX-101 (probable, Havtil 2024) | full 12 | **equipment/04** |
| 25 | lr-drum | LR separator after the JT valve, feeds the shell | sepLR | — | — | 1–3 + checks | — |
| 26 | lr-jt | LR JT valve | jtLR | valve lr | — | full 12 (MV) | v10/docs/08 |
| 27 | sr-k1 | SR compressor, stage 1 | (compDef) | SR1 | — | full 12 | v10/docs/07 |
| 28 | sr-k2 | SR compressor, stage 2 | (compDef) | SR2 | — | full 12 | v10/docs/07 |
| 29 | sr-ic | SR seawater intercooler | swSRic | — | — | full 12 | v10/docs/06 |
| 30 | sr-ac | SR seawater aftercooler | swSRac | — | — | full 12 | v10/docs/06 |
| 31 | sr-sd | SR suction drum | sdSR | — | — | 1–3 + checks | — |
| 32 | schx | Subcooling SWHE (tubes NG, SR; SR boiling in the shell) | SCHX | SCHX | 25-HX-102 (Havtil 2024) | full 12 | **equipment/05** |
| 33 | sr-drum | SR separator after the expander/JT, feeds the shell | sepSR | — | 25-VD-114 (SR receiver, 3.1 barg, −157 °C, Havtil 2024) | 1–3 + checks | — |
| 34 | sr-exp | SR liquid expander with generator | expander | tested separately (v10/docs/09); the integrated basis lets down through the bypass | 25-CT-101 (Havtil 2024) | full 12 | v10/docs/09 (generic) |
| 35 | sr-byp | SR JT bypass valve (parallel to the expander) | jtSR | valve sr | 25-PV-1282B (Havtil 2024) | full 12 (MV) | v10/docs/08 |
| M1–M3 | pr-m, lr-m, sr-m | Electric motors with speed (SC) and power (JC) control; ratings PR/LR/SR 65/32/65 MWe | — | motor limits | — | in the compressor subsystems | — |
| R1 | ff-1 + rv-1 | Ratio control FF-1: NG make-up → LR loop (at the liquefaction SWHE) | FF-1 | not in v10's optimisation | — | full 12, inside the LR subsystem | v10/docs/11 (make-up balance) |
| R2 | ff-2 + rv-2 | Ratio control FF-2: NG make-up → SR loop (at the subcooling SWHE) | FF-2 | not in v10's optimisation | — | full 12, inside the SR subsystem | v10/docs/11 |
| R3 | ff-3 + rv-27 | Ratio control FF-3: make-up "from System 27" → PR loop | FF-3 | not in v10's optimisation | — | full 12, inside the PR subsystem | v10/docs/11 |
| — | lng-out | Model boundary: LNG product | — | Tng4 = −155 °C | — | — | — |
| — | gtg | Power island (5 gas-turbine generators, outside System 25) | — | fuel conversion in J | — | — | — |

Tags marked (Havtil 2024) come from a quote in `context/papers/hammerfest-plant-sources.md`. The
NG2/NG3 to 25-HX-101/102 pairing is still marked "probable" there.

**Existing per-equipment results** (each on its own closure, Jensen 2003 basis, compressors at 75 %;
**not consistent with v10**, which runs at ηs 0.82; details in `context/history/HANDOFF-2026-12-15.md`):

| Equipment | Optimum | Active constraint | SOC result |
|---|---|---|---|
| 1, feed seawater cooler v3 | seawater 352.98 kg/s, J 264.547 kW | C1 (seawater out ≤ 15 °C, SFT permit) | T_so 14.5 °C, mean loss 6.3 kW, worst 18.8 kW; table 10/10/11 (Terkonfirmasi/Sebagian/Belum) |
| 2, precooler (NG1A + NG1B merged) | P_MP 8.6999 / P_LP 3.5844 bar, J 60.105 MW | C1 (T1 ≤ −21 °C) | F_LP, worst loss 0.012 MW |
| 4, liquefaction SWHE | P_low 2.0 bar, J 31.4617 MW | C1 | P_low at 2 bar with a W_LR ≤ 32 MW override |
| 5, subcooling SWHE | W 63.440 MW | C1 only (T_LNG −155 °C, 2.27 MW/K) | dTw → F_SR with a superheat ≥ 10 K override, worst loss 0.024 MW |

Known inconsistency: the SR flow is 464 t/h in NG2 and 632 t/h in NG3.

## 8. Thermodynamics

- **Peng-Robinson for all Hammerfest work** (Pak Risvan 28 Nov; Bennaya confirmed 15 Dec). v10's plant
  model calls `choose('PR')` (`model/v10/plant.py`). Some older files call v10 "SRK"; that is wrong.
- **SRK only for the Jensen & Skogestad 2006 benchmark** (their model is SRK).
- The site model (`src/thermo.js`) has both EOS, with SRK as its default. Comparison of 3 Dec,
  against CoolProp/GERG-2008 (`data/eos_compare.json`):
  - dew and bubble points within about 1 K for both;
  - LNG density at −155 °C: SRK −0.6 %, PR +12 %;
  - NG at −75 °C: SRK −9.6 %, PR +0.6 %;
  - base-case power: PR 10.535 vs SRK 10.860 MW.

  Both use the same Tc, Pc, ω and Cp0, and the SRK kij values (assumed for PR).
- Components: N2, C1, C2, C3.
- PR is the most used EOS for LNG studies, and defensible if results are reported as relative
  losses with an SRK benchmark (research note §4).

## 9. Refrigerant compositions and ratio control

**Compositions that exist (mole fractions):**

| Loop | Jensen 2003, Statoil basis (wt% → mol%) | Jensen & Skogestad 2006 optimum | v10 base |
|---|---|---|---|
| PR | ethane/propane 65/35 wt% (p.10 §3.1, Table E.1 p.54) → C2 0.7314 / C3 0.2686 | C2 0.377 / C3 0.623 | = Jensen 2003 |
| LR | ethane/methane/propane 90/5/5 wt% (Table E.1) → C1 0.0912 / C2 0.8756 / C3 0.0332 | C1 0.0402 / C2 0.8296 / C3 0.1302 | = Jensen 2003 |
| SR | methane/ethane/nitrogen 50/40/10 wt% (text) → N2 0.0743 / C1 0.6488 / C2 0.2769; Havtil 2024: 53/35/11 % without a basis | N2 0.0455 / C1 0.5299 / C2 0.4245 | = Jensen 2003 |
| Feed | N2/C1/C2/C3 0.0181 / 0.9462 / 0.0280 / 0.0077 | 0.0275 / 0.888 / 0.057 / 0.0275 | = Jensen 2003 |
| System 27 stream (FF-3 source) | — | — | 0 / 0.9636 / 0.0286 / 0.0078 (v10 feed without N2, `basis.S27` since 16 Dec) |

- The J&S values come from a poorly rendered PDF; verify them against the publisher's version.
- **Fixed 16 Dec**: the System 27 stream was the *J&S* feed without N2; it is now v10's own feed without
  N2 (basis.py, stream map). Make-up flows are zero in v10, so no v10 number changed.

**The three ratio controls on the reviewed P&ID** (`src/flowsheet.js` l.127–132, `src/pid.js` l.119–131):
- **FF-1**, at the liquefaction SWHE: NG take-off (precooled NG at the LCHX inlet) → LR loop make-up.
- **FF-2**, at the subcooling SWHE: liquefied NG at the SCHX inlet → SR loop make-up.
- **FF-3**, on the precooling line: "from System 27" (N2-free liquefied product) → PR loop make-up,
  drawn in its own colour.
- In each case one valve sits on the make-up line, and the loop circulation is the "wild" flow.

**What is known about their physics** (`model/v10/docs/11.md`, `results/ratios.json`):
- For a loop of inventory M, circulation F, make-up ratio R = m/F from a source of composition z, and
  an equal withdrawal b = m: x(t) = z + (x0 − z)·exp(−R·F·t/M). A constant ratio with one source
  only sets how fast the loop moves toward the source composition.
- **All three make-up sources on the P&ID are methane-rich** (NG or N2-free LNG). Through its
  make-up alone, each loop can only move toward methane. Moving back needs a bleed or vent of the
  light end, or a second source. So the outlet question (§14) decides which compositions are
  reachable.
- This is why Pak Risvan asked on 14 Nov how composition can be optimised before the ratio control
  is defined.

**Done 16 Dec (Phase 2c)**, `equipment/06-ratio-control-composition/`, `model/v10/composition*.py`:
- composition as a decision variable in v10 (J*(x) by rebuilt models, contours, IPOPT per loop and all loops);
- make-up directions FF-1/2/3 evaluated; all raise J (methane-rich sources); optimum make-up = minimum;
- composition optimum (heavier refrigerants) −112.1 USD/h, reachable only with a C2/C3 source or a light-end outlet.
**Still open**: make-up and outlet as model streams with flows (needs the outlet, §14); slow-layer CV loss
for the case that a C2/C3 source exists (loss of holding x*(0) is in composition_dist/zfix).

`optim/mfc` can free composition groups (`z_pr`, `z_lr`, `z_sr`, option `allcomp`), but this was
never run to a result. A first test on 15 Dec had a bookkeeping bug and was deleted.

## 10. Objective and constraints

**Objective** (mode I, fixed LNG production; constants in `model/v10/plant.py`):
- J = fuel cost + CO2 cost, in USD/h.
- Fuel: q [MMBtu/h] = W / η_motor / η_GT × 3.6 / 1.05505585262 × 1.109 (HHV/LHV), with
  η_motor 0.97 and η_GT 0.42 (5 × LM6000, 42 %, NTNU TEP10 slides). Fuel cost = 9 USD/MMBtu × q.
- CO2: 0.05306 t/MMBtu × q, priced at 86.69 EUR/t × 1.10 USD/EUR.
- Grid power = 0.
- Compressor ηs 0.82 [ASUMSI]. With 0.90 the plant gives 127.1 MW, which matches OGJ's 127 MW.
- `context/project.md` still says η_GT 0.40; v10 uses 0.42.
- Mode II (feed free): LNG is sold at 9 USD/MMBtu HHV [ASUMSI].
- At fixed production, ΔJ/J = ΔW/W.

**Constraints** (J&S 2006 plus plant limits, as in v10):
- superheat ≥ 10 K at the 4 compressor suctions;
- T_LNG ≤ −155 °C;
- P_low ≥ 2 bar;
- SR discharge ≤ 60 bar;
- motors ≤ 65/32/65 MWe;
- PR fully condensed at the condenser outlet;
- exchanger UA ≤ plant UA (fixed area);
- minimum approach;
- phase guards.

**v10 nominal optimum** (`model/v10/STATUS.md`):
- W 139.819 MW, J 18 259.21 USD/h (fuel 11 688.18 + carbon 6 571.03).
- Pressures (bar a): PR Ph 23.98 / Pm 8.49 / Pl 2.90; LR Ph 19.70 / Pl 2.09; SR Ph 60.00 / Pm 30.91 / Pl 2.15.
- NG 12.0 → −19.9 → −52.4 → −85.0 → −155.0 °C.
- Motors 58.11 / 32.00 / 54.03 MWe.
- 14 active constraints, 2 of them phase-regime guards; 2 free directions (SR1.T2, F.pr2).
- Verification: 30/30 multistarts and seven 21 × 21 grid sections.
- Fast-layer SOC by regions: 29/29 cases, worst loss 3.47 USD/h at benchmark noise.
- Back-off on measured active constraints is the dominant loss: the T_LNG price is 248.3 USD/h per K.
- With the LNG-temperature error at 0.4 K the worst back-off loss stays within 2 % (sweep 15 Dec:
  0.4 K → 180 USD/h, 0.99 %; 0.8 K → 316 USD/h, 1.73 %; random sign 0.4 K → 309.5 USD/h).
- **All of this is at fixed composition.**

## 11. Code base

| Path | What | State |
|---|---|---|
| `model/v10/` | Plantwide equation-oriented model, CasADi + IPOPT, PR, Hammerfest scale (Jensen 2003 feed), 12 MVs (W_PR1, W_PR2, W_LR, W_SR1, W_SR2; valves pr1, pr2, lr, sr; Ph PR, LR, SR), regime switching, region SOC, back-off, RGA, dynamics, ratio balances | **Base for all further work.** `STATUS.md` is generated from `results/*.json`. Rebuild: `python -I model/v10/run_all.py` from the repo root (about 5–10 min). `docs/*.md` predate the regime correction: method text yes, numbers no. `soc_region.py` has error levels `benchmark`, `instrument`, `design` (T_LNG 0.4 K) and `tlng<x>` |
| `optim/mfc/` | EO MFC on the J&S basis (SRK and PR state blocks, flash kinds, sections in N intervals, regime rules); `downstream.py` gives full-plant downstream cost curves | **Required by the equipment code**: equipment 01 uses `downstream.py`, equipment 02 reads `optim/mfc/results/op.json`. v10 carries its own copy in `model/v10/optim/mfc/` (newer `mfc.py`, `eo.py`, `srk.py`), which is what `basis.py` imports when v10 runs. Do not delete either. |
| `model/v10/composition.py`, `composition_run.py` | Composition as an operating variable: J*(x) by rebuilt models with continuation and guard release, make-up directions, contours, composition optimum (per loop, all loops), disturbances | 16 Dec. Results `results/composition_*.json`; logs `logs/`. Every new module must call `choose('PR')` |
| `equipment/00-plant-map/` | Stream map S01–S63 and unit cards (steps 1–3) for all P&ID positions, from v10 mode I | 16 Dec; checkpoint 1 sent to Bennaya |
| `equipment/06-ratio-control-composition/` | Steps 1–12 for the ratio controls FF-1/2/3 and loop compositions; figures and checkpoint-2 PDF | 16 Dec |
| `optim/vh2015/` | Verheyleweghen 2015 two-stage cycle in CasADi + IPOPT | Reproduces the thesis |
| `optim/cooler/` | Seawater cooler helpers | — |
| `equipment/01, 02, 04, 05` | 12-step code, results, figures, PDFs | Done on per-unit closures (§7). `equipment/tools/` holds fitting, annotation and SIMC tuning |
| `src/`, `build.py`, `site/`, `data/`, `tools/` | Website (Vercel): P&ID, flowsheet, unit pages, JS SRK/PR model | Live at https://ta2627-01-038.vercel.app (`noindex`). `python3 tools/verify.py` must show 0 errors before pushing `main`. `data/` was computed before the product-boundary change |
| `reference/verheyleweghen-2015-matlab/` | Original MATLAB code | Reference |
| `context/b200-b300/build/` | Builders for B200/B300 (`build_b200.py`, `build_b300.py`, `calc_b300.py`, `lib.py`, `fig/`, `make.sh`, `toc.py`) and `calc.json` | Kept; drafts deleted 15 Dec, rebuilt in Phase 3 |

**Deleted on 15 Dec** (recover with `git show 7fa383f:<path>`):
- `model/gpt-v0.8`: its sources, assumptions and search logs moved to `context/sources-gpt-v08/`;
- `model/v09`: its `EQUIPMENT_12_STEPS.md` moved to `context/history/`;
- `reference/gpt-v10-delivered`;
- the B200-002 and B300-001 drafts;
- `submissions/b200-001.pdf`.

Environment notes:
- Python 3.13 and CasADi 3.8 were used for v10 (`model/v10/requirements.txt`).
- Node is needed for the site bridge (`optim/mfc/js/bridge.js`) and the build.
- Bennaya's local working copy is `D:\ITB\Semester 7\Akademik\EL4090 - Proposal Proyek Akhir\W15`.

## 12. Working and writing rules

**Documents for the supervisors**:
- Bahasa Indonesia, academic and plain ("perlu, cukup, tidak berlebihan").
- No analogies.
- No mention of AI or tools used to write them.
- Engineering content only.

**Sourcing**:
- Every number has a source: author, year, page, exact quote. Quotes go in a box in equipment PDFs.
  A number without a source is **[ASUMSI]**.
- Every equipment document ends with "Ringkasan angka dan asumsi": No | Besaran | Nilai | Status |
  Sumber atau dasar. Status is one of **Terkonfirmasi** / **Sebagian** / **Belum**. It ends with a
  line naming the entries that matter most.
- No number enters a document until its quote has been checked in the source itself.

**Presentation**: goal → problem → method → result; graphs over tables. In equipment PDFs, each of
steps 9–12 starts on a new page.

**Chat with Bennaya**: English, brief, no analogies. Ask Bennaya before expensive or irreversible steps;
otherwise proceed. When Bennaya says push something, push it.

**Other assistants**:
- Search prompts go in the chat as one paste-ready block (`context/search-prompt.md`). The answers
  are kept in `research/<equipment>/`.
- Pak Risvan warned against ChatGPT before understanding: "garbage in - garbage out".
- The supervisor's annotated screenshots (`context/feedback/img/`) are not sent to other LLMs.

**Repo**:
- Commit as `sundaysiagian <sundaisy742753@gmail.com>`; Vercel Hobby deploys only the owner's commits.
- Work on branch `work`, merge to `main` after `python3 tools/verify.py` shows 0 errors. Push with
  `git push origin work:refs/heads/work` and `git push origin work:main`.
- The repository is public by Bennaya's choice. Commercial textbooks stay off it
  (`course/textbooks/README.md`).

**Website rules** (`CLAUDE.md`) apply to the site only: presentation style, no change framing, six
pages, no AI-looking styling.

## 13. Documents: B100, B200, B300

**B100 rev 2** (30 Oct, `submissions/b100-002.pdf`; digest `course/notes/00_B100_digest.md`):
- Problem: as feed, seawater and power limits change, MFC operation drifts from the optimum.
  Existing studies fix the refrigerant composition, and there is no way yet to adjust it without
  crossing limits.
- Chain: P1–P5 → O1–O5 → N1–N5 → F1–F5. Kano: N2 and N3 are knock-out.
- Chosen concept: S2 SOC (AHP 0.403).
- Product form: hardware-in-the-loop (HIL) prototype. A PC runs the virtual MFC model, a physical
  controller holds the logic and limits, and the team builds an interface board; plant protection
  stays independent. B100 committed to the composition layer: "composition changed via add/remove
  ratio", a rate limit on setpoint and composition, and Tabel A5 shows a 2.22 % power gain from
  re-optimised composition on the old academic model (12.740 → 12.457 MW). B200/B300 must deliver
  what B100 promised. The fixed-composition models since then contradict it.
- Limits: 2 people, 32 weeks, cash ≤ Rp1.5 juta, no plant data, setpoint layer only, low voltage.
- Tabel 8 lists limitations and treatments: transitions, optimum on limits, local H, bad data,
  auto/manual.
- Targets SP1–SP7; test design of 27 conditions.

**B200 rev 002 and B300 rev 001** (to rebuild; the chain is in `context/b200-b300/TRACE.md`;
templates in `course/templates/`):
- **B200**: specifications SP1–SP8, each traced to B100. Measurable, with a stated instrument or
  method ("jangan ukur lingkar perut dengan penggaris"), traceable down to B100. Includes
  robustness and stress tests. Bab 1–2 ≤ 6 pages.
- **B300**: design. It must contain a block diagram (level 0/1: M1 offline design tool, M2 virtual
  plant with fault injection, M3 controller on an ESP32-DevKitC V4 WROOM-32D (M3.1 link, M3.2
  c = Hy, M3.3 PI with selectors, M3.4 limiter and back-off, M3.5 mode manager, M3.6 log), M4
  interface board, M5 power), a state diagram (INIT, MANUAL, AUTO, BACKUP, FAULT), a DFD level 0/1,
  architecture alternatives (K-A, K-B, K-C), the error budget, BOM Rp1.312.200, and a Gantt chart.
  Bab 1–4 ≤ 8 pages.
- **Rebuilt 16 Dec** (`context/b200-b300/B200-TA2627.01.038-002.pdf`, `B300-TA2627.01.038-001.pdf`): the errors below are
  fixed and the composition layer is in (TRACE.md, top note).
- **Known errors in the deleted drafts, fixed in the rebuild**:
  - "persamaan SRK" (the model is Peng-Robinson);
  - the fixed-composition basis everywhere, with no ratio-control or composition layer;
  - E2 at T_LNG 0.8 K (design level 0.4 K);
  - the base-layer pairing in region R0 missing. That pairing: sh1←pr1, sh2←pr2, sh3←lr, sh4←sr,
    T_LNG←W_SR1, RGA diagonal 0.94 / 0.84 / 0.91 / 0.69 / 0.73.
- **What composition changes in them**:
  - F1/SP1 measure the loss with composition free;
  - the model description includes make-up and outlet;
  - the M1 and M3 outputs include ratio setpoints;
  - the I2 slots carry the ratio controllers.
- A claude.ai study guide ("Panduan belajar dan pertahanan B200–B300") exists in Bennaya's account,
  with sections 1–3 written on the fixed-composition framing. To be revised.

## 14. Open questions

1. **Outlet of each refrigerant loop** that balances its make-up: vent or bleed to fuel gas, or an
   inventory change. Pak Risvan 28 Nov: "perlu identifikasi outletnya." This decides which
   compositions are reachable (§9). 16 Dec result: with the P&ID's methane-rich sources no outlet
   reverses the direction (C1 still rises per mole exchanged even with a vapour vent); the heavier
   optimum needs a C2/C3 source. Asked in checkpoint 2: is there a C2/C3 make-up off the System 25 P&ID?
2. Meaning of "50-50" in the 27 Nov ratio-control remark: a 50-50 flow split, or a mixture fraction.
3. Where exactly the System 27 stream enters the PR loop, and the exact take-off points of FF-1 and
   FF-2 (ours are approximate).
4. Function of PR flash drums pr-aux1 and pr-aux2.
5. "0.1" (pre-27 Nov remark): Pak Risvan does not recall it. Working choice: ±0.1 mole-fraction
   bounds on refrigerant composition.
6. Plant data not in the literature: exchanger ΔT_min, superheat setpoints, Melkøya seawater range,
   gas-turbine limit. Pak Risvan has them but wants a continuation from a model that runs.
7. One SR flow for the cold end (464 vs 632 t/h) and one basis from feed to LNG for all unit cards.
8. Which cycle has the 32 MW motor. Public sources give only 2 × 65 + 32 MW.
9. Calendar: EL4090 W1 = 24 Aug 2026 and EL4091 W1 = 18 Jan 2027 are still to confirm.

## 15. Plan, 15–17 Dec (agreed with Bennaya 15 Dec 22:57 WIB)

- **Phase 1, tidy up (15 Dec night)**:
  - delete superseded material;
  - push the WhatsApp chat;
  - write LESSONS.md and this file;
  - record decisions;
  - copy papers, the open textbook and the templates from Bennaya's D: drive;
  - verify and push.
- **Phase 2, the work (16 Dec)**:
  - (a) Stream and unit map from v10's base case for all 35 positions: every stream with from/to,
    P, T, flow, composition. *Checkpoint 1*: Bennaya checks it against the P&ID.
  - (b) A card per position with steps 1–3, split out of v10's equations, every parameter sourced
    or [ASUMSI].
  - (c) Ratio control and composition inside each loop's subsystem: make-up sources as on the P&ID,
    outlet assumption. *Checkpoint 2*: Bennaya approves the outlet assumption. **Done 16 Dec**
    (`equipment/06-ratio-control-composition/`), checkpoint 2 sent; (a) and (b) done, checkpoint 1 sent.
  - (d) Steps 4–12 per cost-relevant subsystem with composition free (make-up directions θk); plant
    cost as the sum, checked against v10. Slow-layer CV loss table. *Checkpoint 3*: results.
- **Phase 3, documents (16 Dec evening to 17 Dec 06:00)**:
  - rebuild B200-002 and B300-001 from the builders, with PR, per-equipment models, composition
    through ratio control and traceability to B100;
  - a short Bahasa brief for Thursday.
- **Risk**: step 2(d) can slip. Fallback for Thursday: complete inputs and outputs for every unit
  and full 12 steps for the main subsystems, with the rest scheduled for the Friday submission.

### 15b. 16 Dec morning: clusters A–F (Bennaya 05:45 WIB: modelling first, documents after)
- **A (done):** open assumptions settled from public sources, `context/research/2026-12-16-hammerfest-assumptions.md`;
  every source in `papers/` (public) or W15\Sources (magazines), pages in `context/papers/README.md`.
- **Mode I corrected:** the stored guard RPC-LP.sr5 = V! held the optimum (LESSONS 13). New base
  `model/v10/results/mode_I_released.json`: J* 18,254.657 USD/h, 12 active constraints, 4 free directions
  (PR 2, LR 1, SR 1). Everything computed on the old point (soc.json, robust SOC, rga/dynamics, composition
  study, B200/B300 numbers) is to be redone in E/F.
- **B (done):** PR loop on v10, `model/v10/loops.py` + `equipment/tools/loopdoc.py` → `equipment/07-pr-loop/`
  (PDF, panduan, naskah). Coupling test: PR is not separable (interface T_ng,2 works both ways); SOC with
  flow ratios: T_ng,2 and F_PR,LP/F_ng.
- **C (done):** SR loop, same tools → `equipment/08-sr-loop/`. Coupling: F_SR locked by the shared exchangers;
  SR alone would lower P_SR,h to 58.86 bar, the plant keeps 60 bar: SR optimised in the plant model. CV for the SR
  direction P_SR,m. Plant data check `results/loop_sr_opcheck.json`: as-operated SR composition reproduces the
  receiver temperature (-156.8 vs -157 C).
- **D (done):** LR loop → `equipment/09-lr-loop/`. LR motor (32 MW) is the only active machine limit (37.5 USD/h per MWe);
  LR optimised in the plant model; CV T_ng,3. Decide in E: motor ratings as shaft power (IEC 60034-1) or electrical (v10 now).
- **E (done, 16 Dec late morning):** motor ratings read as shaft power (Bennaya; Siemens 2020 "output", IEC 60034-1 5.5.3;
  SATE 2007 labels them MWe: confirm with Pak Risvan). regime.derive releases binding guards (rule 3); every model build
  starts from the regime optimum (LESSONS 14-15). New mode I: J* 18,219.95 USD/h, W 139.519 MW, same 12 active constraints;
  regime-free cross-check 18,219.94. Redone at this point: run_all pipeline (RGA, closed loop, multistart, borders, dynamics,
  robust SOC benchmark/instrument/design, regions, figures, status), composition study (joint optimum -163.3 USD/h from the
  combined per-loop optima), PR/SR/LR loop documents, plant map and 41 unit cards, v10 update pages for equipment 01/02/04/05
  (01: v10 price 156 kW/K, C1 drops out, hold T_so at 14.2 C; 02/04/05: steps 4-12 in the loop documents).
- **F (done, 16 Dec evening):** B200-002 and B300-001 rebuilt at the new mode I (numbers read by
  context/b200-b300/build/angka.py from model/v10/results; error-budget sweep tlng0.4/0.6/0.8/1.28 rerun at the new point)
  and rewritten in plain Indonesian in the style of B100 (no calque; read through three times). Composition layer as in
  equipment/06: FF at minimum make-up; composition held at x*(0) by component make-up and vent/drain if the C2/C3/N2
  sources are confirmed. Talk script for 17 Dec updated. Website left alone (Bennaya: not used until next year).
- **Slides (done, 17 Dec early morning):** 37-slide Slides artifact "B200–B300 TA2627.01.038: Spesifikasi dan Desain
  Sistem" in the Monev draft-13 design; each slide labelled with its B200/B300 subsection, references [1]–[42] the same on
  every slide; generator in git history. Figure labels fixed to the text (17 setpoints, 3–4 values of c,
  PR motor override, state machine = Gambar 3) and B300 rebuilt. SP1 wording made exact: SP1b/SP1c hold up to
  T_LNG 0.8 K; the design keeps 0.4 K so that the random-sign worst case also stays under 2 %.
- **Open for Pak Risvan:** FF-3 "from System 27" content (A1); motor ratings shaft or electrical (A15); C2/C3 from
  System 26 and N2 from the air separation unit as refrigerant make-up; the outlet of each loop.
- 17 Dec 2026: B200–B300 presented; supervisor feedback in context/feedback/2026-12-17-presentasi-b200-b300-catatan.md, summary in context/decisions.md (17 Dec)
- 18 Dec 2026: product reframed as an SOC test bench (two boards, real signals); brief in context/decisions-2026-12-18-testbench.md; B200–B300 deck 18 Dec, submission 20 Dec
- 19 Dec 2026: plant model finished on branch model-1812 (composition free through FF-1/2/3, 12 steps for every unit in equipment/10–52, cost superposition, SOC under noise and back-off, plant emulator for the Jetson in model/emulator/); report context/model-1812/MODEL-REPORT.md, decisions context/model-1812/DECISIONS-PENDING.md
- 20 Dec 2026: B200 rev 003, B300 rev 002 and the seminar slides (`submissions/TA262701038_SemproFinal.pdf`) submitted
- 24 Dec 2026: one-loop PoC demo on a laptop (`poc/`) and the defense study module (`defense/`)
- 26 Dec 2026: `defense/START-HERE.md` written as the entry point for studying with GPT; defense on 4 Jan 2027
- 27 Dec 2026: seminar deck `submissions/TA262701038_Seminar.pptx` and `.pdf` (63 slides) and the matching defense module; superseded decks and their generators are in git history only (`git show 01a1572:<path>`)
- 29 Dec 2026: GPT's 40-page defense module added beside the 88-page one (`defense/Modul-sidang-4-Jan-versi-GPT.pdf`); both are kept
- 1 Jan 2027: current seminar material is in `defense/current/` (122 slides, guide, script); schedule with W1 = 1 February and PoC as simulation, see context/decisions.md

## 16. File map

**Root**:
- `LESSONS.md` (read first) and `CONTEXT.md` (this file);
- `CLAUDE.md` (site rules) and `AGENTS.md` (pointer);
- `build.py`, `vercel.json`.

**`context/`**:
- `feedback/`:
  - `whatsapp-group-chat.txt` (full group chat, 9 Sep–14 Dec; the two senders shown only as phone
    numbers in the export are labelled with their names);
  - meeting notes (`bimbingan-1-notes.txt`, `2026-11-earlier-risvan-notes.md`,
    `2026-11-27-risvan-progress-report.md`, `2026-11-28-risvan-answers.md`,
    `2026-12-04-risvan-feedback.md`);
  - `img/`.
- `decisions.md` (log, newest first) and `open-questions.md`;
- `project.md` (older definition; objective constants partly superseded, §10);
- `spec-2026-11-27.md` and `briefing-2026-11-28-id.md`;
- `papers/`, one note per paper (index `README.md`; plant quotes `hammerfest-plant-sources.md`;
  `jensen-2003-thesis.md`; `jensen-skogestad-2006-mfc.md`; `skogestad-soc-core.md`;
  `verheyleweghen-jaschke.md`; `verheyleweghen-2015-code.md`);
- `research/2026-12-15-composition-research.md`;
- `sources-gpt-v08/`;
- `history/`: old HANDOFF and AGENTS, v0.9 equipment steps;
- `b200-b300/`: `TRACE.md`, `build/`, `build26/` (builders of the signed B200/B300) and the cited B200 rev 002 and B300 rev 001 PDFs;
- `search-prompt.md`.

**Other folders**:
- `papers/`: PDFs.
- `course/`:
  - ITB rules: CEP050, Pedoman TA Capstone, Washington Accord;
  - `ppa/` (lecture slides), `notes/` (digests), `templates/` (B100/B200/B300/logbook 2026),
    `textbooks/` (index and the open textbook).
- `submissions/`: B100 rev 2, the Monev slides, the slides handed in on 20 Dec, and the seminar deck.
- `tools/deck/`: link checker and PDF link writer for the deck. `context/gaya-bahasa.md`: Bahasa Indonesia style guide.
- `research/`: answers from earlier source hunts, per equipment.
- `equipment/`, `model/v10/`, `optim/`, `reference/`, `src/`, `site/`, `data/`, `tools/`: §11.

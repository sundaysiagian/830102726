# Audit DIETER-C: Dieter & Schmidt, Engineering Design (planning, modelling, risk/reliability/safety, robust design, cost)

## 1. Header

**Source:** G. E. Dieter and L. C. Schmidt, *Engineering Design*, McGraw-Hill. File: `Engineering_Design_-_Dieter.pdf`.
**Edition warning:** the title page and the copyright page of the supplied PDF say **FOURTH EDITION, © 2009** (ISBN 978-0-07-283703-2). The brief calls it "5th ed.". Chapter numbering below is that of the PDF. If a reference is added to B300/slides it must say "ed. ke-4, 2009" unless the team has a 5th edition in hand. Book page numbers quoted are the printed ones.

**Read in full (as assigned):** PDF 172–180 (§4.9 Planning and scheduling, book pp. 146–154); 437–482 (ch. 10 Modeling and simulation, pp. 411–454); 695–848 (ch. 14 Risk, reliability and safety, pp. 671–718; ch. 15 Quality, robust design and optimization, pp. 721–7xx; ch. 16 Cost evaluation, pp. 779–822); 917–919 (§18.9–18.10, pp. 891–893).
**Skimmed, not read line by line:** the long worked examples and end-of-chapter problems of ch. 14–16 (weibull/statistics 14.2–14.3, SPC control charts 15.5, ch. 16 cost-accounting detail 16.2–16.4 and 16.9–16.13 manufacturing costing), and §15.8 numerical optimisation methods (only the constraint / Lagrange multiplier part was read). These parts do not bear on a software-controller specification, so nothing is lost for this audit.
**Deliverables read:** B200-002 (all 14 pp., text; PDF tables checked via text), B300-001 (all 17 pp., text; Gambar 6 `gantt.png` and Gambar L1 `scurve.png` looked at as images), slides.md (37 slides + notes).
**Could not do:** I did not re-run model v10, so numbers are only checked for internal arithmetic. I did not check the datasheets [9],[10],[18],[19].

**Independent arithmetic checks done (all pass unless listed in section 4):** L5 sum 1.112.200 + 200.000 = 1.312.200, sisa 187.800, cadangan 18,0%; PCB 100 cm² × 1.200 × 3 = 360.000; error budget percentages against J_opt 18.219,95 (0,72 / 0,81 / 1,54 / 2,29 / 1,48 / 2,37 / 2,95 %); 0,05^(1/3600) = 99,92%, 0,05^(1/30) = 90,5%; 1 − e^(−30/134) = 20%; CPM forward/backward pass of the L7 network gives project length 16 weeks, float A=4, D=1, G=1, K=1, L=5, N=1, and critical path B-E-H-I-J-M-O plus C-F-H, exactly as B300 §4 states; 38 person-weeks = sum of activity durations × owners.

---

## 2. Requirements from the source

Tags: REQ = the book states it as a necessary element or step; REC = recommended practice. "Dieter" page = printed page.

**Planning and scheduling (§4.9)**
- R1 REQ. Planning = identify key activities and order them; scheduling = place them on the calendar (p.146). Decisions are made on performance, time, cost and **risk**; acceptable risk levels for performance, time, cost must be set and **monitored** (p.146–147).
- R2 REQ. WBS: divide the project into manageable segments so the full scope is understood; list tasks preferably as **outcomes (deliverables)**, not actions; show estimated time per outcome in **person-weeks** (two persons for two weeks = four person-weeks); example has three levels (objective, phases, outcomes) (p.147–148, Table 4.6). Table 4.6 includes a "reliability and failure with FMEA" task and a "design for robustness" task.
- R3 REQ. Gantt chart: tasks on the vertical axis, time on the horizontal; bars = start to completion; shows milestones (design reviews) and, in practice, current date and completed work (p.147–149).
- R4 REC. Gantt chart weakness: does not show how a delay propagates; so use a network logic diagram (p.149–150).
- R5 REQ. CPM: activities, events, precedence logic, duration D, ES, LS, EF, LF, total float TF = LS − ES; critical path = longest path, TF = 0; activities with slack identified; slack is "not licence to ignore" (p.149–154, Tables 4.7–4.9).
- R6 REC. Durations are "most likely" estimates from records, calculations, legal and technical limits; PERT uses probabilistic estimates (p.153–154).

**Modelling and simulation (ch. 10)**
- R7 REQ. Model-building steps: problem statement; design decision the model must support; **model boundaries**; available information; physical laws; **assumptions stated**; construct and **verify**; analysis; **validate against experimental data** (§10.2.1, p.414–415).
- R8 REQ. Validation shows whether the model is a faithful representation and the **level of accuracy** to expect; vary inputs over a wide range, check limits of performance, check sensitivity of outputs to inputs; "full validation requires a set of critical tests" (p.419).
- R9 REQ. An empirical/curve-fitted model is valid **only over the range tested** (p.419).
- R10 REC. Guidelines (p.453): no complicated model where a simple one will do; model no better than its inputs; models validated before implementation; never press a model to do what it was not meant to do; a model cannot replace decision makers.
- R11 REC. Simulation is needed when behaviour changes with time; a simulation model is verified against historical inputs; Monte Carlo = repeated random sampling to get "statistically reliable answers" (§10.7, p.446–452).

**Risk, reliability, safety (ch. 14)**
- R12 REC. Risk classes tolerable / acceptable / unacceptable; ALARP (§14.1.3, p.673).
- R13 REQ. Reliability = probability of performing without failure for a **specified time under specified conditions**; R(t)+F(t)=1 (§14.3, p.685). Series system R = ΠRi; parallel R = 1 − Π(1−Ri); n-out-of-m (p.696–698). Standby redundancy depends on the reliability of the **sensing and switching unit**, which "frequently is the weak link" (p.698–699, p.704).
- R14 REC. Design aims: Pf about 10⁻⁶ for structural; 10⁻⁴ to 10⁻³ for unstressed applications (p.703). Ways to raise reliability: margin of safety, **derating**, redundancy, durability, damage tolerance, ease of inspection (p.703–705).
- R15 REC. Reliability work runs through all design stages: estimate required reliability early; at embodiment investigate redundancy, **establish failure modes / FMEA, estimate MTBF**, run prototypes under the widest range of conditions; field feedback (Fig. 14.10, p.701–702).
- R16 REQ (FMEA content). FMEA is bottom-up from functions; predicts (1) what can fail, (2) effect on system, (3) steps to prevent the failure or its effect (p.707). Ratings: **Severity** (Table 14.12, 1–10; organisations often require immediate redesign at 9–10), **Occurrence** (Table 14.13, 1–10 with approximate probabilities 10⁻⁶ to 0.5), **Detection** (Table 14.14, 1–10); **RPN = S × O × D** (Eq. 14.38) (p.707–709).
- R17 REQ (FMEA procedure, 11 steps, p.710–711): list functions; ask what if the function fails / at the wrong time / in the wrong sequence / completely; list failure modes per function; describe effects (**local, then subassembly, then total system**); rate severity; identify **causes** (root cause); rate occurrence; state how the failure will be **detected**; rate detection; compute RPN; define **corrective action and assign an owner** (action may be "no action required"); re-rate after action (Example 14.8 sheet columns: function, failure mode, effects, causes, detection, S, O, D, RPN, recommended action, new S, O, D, RPN).
- R18 REC. Do not decide by RPN alone: a high-severity mode with a low RPN (e.g. S=9, O=4, D=1) outranks a low-severity mode with high RPN; use the severity-vs-occurrence plot (Fig. 14.13, p.709–710). A threshold such as RPN > 100 or 200 is common, but a high RPN caused only by "undetectable" is not a rational trigger.
- R19 REQ. Failures come from four categories: hardware, **software, human, organizational** (§14.6, p.712–713). Hardware causes include design deficiencies, inadequate knowledge of service loads, improper testing, overload and abuse, environment beyond design (p.713).
- R20 REQ. Design for safety, three tiers in order: (1) design hazards out; (2) if impossible, add protective devices (cut-offs, relief valves); (3) otherwise warn (§14.7, p.715–716). **Fail-safe** variants: fail-passive (drops to lowest-energy state, stays off until corrected), fail-active (stays energised in a safe mode, e.g. standby), fail-operational (keeps the critical function) (p.716).
- R21 REC. Safety guidelines: identify hazards; test prototypes to reveal overlooked hazards; make it easier to use safely than unsafely; humans will do foolish things, allow for it; electrical interlocks (p.717).

**Robust design, optimisation (ch. 15)**
- R22 REC. Robust design = low sensitivity to variation; noise factors: variational, inner (drift, ageing), design, external (p.747–748). Taguchi quadratic loss L(y)=k(y−m)² (p.745–746). Parameter design by designed experiments (fractional factorial), then a **confirming experiment** (6 steps, p.751–752).
- R23 REC. Optimisation: objective, equality and inequality constraints; Lagrange multipliers give the sensitivity of the optimum to a constraint (§15.8, p.756–761).

**Cost (ch. 16, 18)**
- R24 REC. 70–80% of product cost is locked in during concept/embodiment design, so estimate early (p.779). Estimation by analogy, parametric, or detailed breakdown; detailed method for final estimates; check the **basis** of quoted prices (e.g. FOB, delivery added) and correct for escalation (p.789–790, 822).
- R25 REC. Trade-off rules: quantify the profit impact of a cost overrun and of a **delay**; rules are linear, case-specific (Table 16.3, p.800). Life-cycle cost includes first, one-time, operating, maintenance and other costs (p.818–819).
- R26 REC. Sensitivity analysis: vary one factor over a reasonable range, others at expected value; break-even; uncertainty by optimistic/most-likely/pessimistic (mean = (o+4m+p)/6) (§18.9–18.10, p.891–893). "Precision of the estimates" limits the precision of the calculation (p.822).

---

## 3. Compliance matrix

| R | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 plan/schedule, risk monitored | – | §4, L7 | 31 | PARTLY | Schedule exists; no schedule/cost risk register or acceptable-risk level (section 4, M3). |
| R2 WBS | – | L7 text (level 1 only) | 31 (mentions only) | PARTLY | Six level-1 groups, tasks A–O named only inside Gambar 6; no per-task person-weeks; tasks are mostly actions ("Uji…", "Integrasi…"), not deliverables. |
| R3 Gantt | – | Gambar 6 | 31 | MET | A–O, owners [B]/[Y], milestones B400/B500, float hatched. No "progress/today" convention (REC only). |
| R4 network | – | L7 text | not shown | PARTLY | Network given as a text list; no diagram. Correct (checked). |
| R5 CPM | – | §4, L7 | 31 | MET | ES/LS/float values reproduce; float definition stated. EF/LF table not given (fine). |
| R6 durations basis | – | – | – | MISSING | No statement where the durations come from (most-likely? past work?). |
| R7 model-building steps | SP7, L3, L4 | §2.3, §3.2.4 (Tabel 4) | 13, 17, 29 | PARTLY | Purpose, boundary (PR+LR+SR, no scrub/NRU), assumptions [ASUMSI], verification (SP7) present; **validation against experimental data absent** (no plant data). |
| R8 validation, accuracy, sensitivity | SP7, SP8a, L4 "Skala" | – | 13, 17 | PARTLY | Wide input sweep (D, T27, capacity 107,8%) yes; sensitivity of the *results* (λ, H, regions) to model error: only "no SP2 violation" is checked, not loss. Accuracy of the plant model is not stated. |
| R9 valid range | L4 SP2/SP8 | Tabel L6 last row | 7, 34 | MET | 10 of 33 D cases excluded, capacity limit 107,8% stated. |
| R10 guidelines | SP7 note "SP1 hanya dinilai bila SP7 lulus" | Tabel 4 row "Model kilang di M2" | 29 | MET | Simple quasi-steady model chosen with reasons. |
| R11 simulation / Monte Carlo | SP2, SP8, L2 | M2.3 | 16 | PARTLY | Dynamic runs 3600 s yes; random-sign error uses **one fixed seed per case** (SP2 procedure), no repeated draws, no confidence statement. |
| R12 risk class / ALARP | SP8 "pencegahan = proteksi kilang" | L6 | 34 | MISSING | No statement of which residual risks are accepted and by whom. |
| R13 reliability definition, series/redundancy, switch weak link | §2.3 (0,05^(1/n)) | §2.1, L6 | 15, 16, 20 | PARTLY | Confidence bound used correctly. No system-level reliability (ESP32, Jetson, UART, PSU in series), no discussion that the base-layer takeover (M2.2) is the "switching unit". |
| R14 Pf target / derating / redundancy | SP5 criterion | spare ESP32 in L5 | 16 | PARTLY | SP5 accepts "keandalan ≥ 90%" (Pf up to 10%); back-off is a derating-type measure but is not described as such. |
| R15 reliability activities by stage | – | L6 | 34 | PARTLY | Failure modes listed; no MTBF/failure-rate estimate, no prototype stress test beyond T-SP8. |
| R16 FMEA ratings + RPN | – | L6 | 34 | **MISSING** | Table L6 has columns Kegagalan, Deteksi, Respons, Uji only: no severity, occurrence, detection rating, no RPN. |
| R17 FMEA procedure (functions, effects, causes, owner) | – | L6 | 34 | MISSING | No effect column, no cause column, no owner, no re-rating. 10 rows, not derived function by function from M1–M5. |
| R18 interpret beyond RPN | – | L6 | 34 | MISSING | The highest-severity row (bias ±5%) has only "dilaporkan". |
| R19 four failure categories | – | L6 | 34 | PARTLY | Hardware/data link and software/parameter file covered; **human** (wrong mode key, wrong parameter file loaded) and **organizational** categories and power/USB loss (M5), OLED/button (M4), Jetson crash, Ethernet loss (I5) absent. |
| R20 design for safety tiers, fail-safe | SP5, SP8 | §3.2.1, L6 | 24, 34 | PARTLY | BACKUP = hold last setpoint (fail-operational/passive hybrid); no statement of tier, no limit on hold time, no conservative fallback. |
| R21 foreseeable misuse / test | SP4b (5 outsiders) | M4 | 11 | MET | Usability test with outsiders; INIT never goes straight to AUTO (§3.2.1). |
| R22 robust design, noise, confirming test | SP8a (2³ corner runs) | – | 13, 16 | PARTLY | 8 corner combinations of UA, ηs, actuator τ is a full-factorial design: good. Reports only SP2 violations; no economic loss under mismatch; no sensor drift (inner noise). |
| R23 Lagrange multiplier | – | §3.2.4 error budget, L4 | 30 | MET | λ = IPOPT multiplier used as shadow price; linear estimate compared with simulation. |
| R24 cost estimate basis | – | L5 | 32 | PARTLY | Detailed catalogue prices with vendor and date; basis (PPN, shipping, price validity) not stated; some prices dated 29 Okt vs 15 Des. |
| R25 trade-off / delay cost, LCC | – | – | – | MISSING | No statement of what a slip or a PCB re-spin costs against the Rp187.800 margin. (REC only.) |
| R26 sensitivity of cost | SP1 sensitivity to TLNG error (L4) | §3.2.4 | 30 | MET (error budget) / MISSING (BoM) | The operating-cost sensitivity is exemplary; the Rp1,5 juta budget has no sensitivity. |

---

## 4. Issues

### CRITICAL

**C1. Planned effort exceeds the team's capacity, and the plan double-books each owner in weeks 17–20 (B300 L7, Gambar 6, Gambar L1, slide 31).**
- L7: "kurva-S dihitung dari orang-minggu terencana (total 38)". Two students over weeks 17–32 (16 weeks) = **32 person-weeks at 100%**. 38 > 32 before any allowance for other courses, illness or the exam period. The S-curve's first point (10,5% = 4/38) means 4 person-weeks of work in week 17 with two people.
- From the owner tags on Gambar 6: week 17 = A[Y], B[B], C[B], D[Y]; week 18 = B[B], C[B], D[Y]; week 19 = D[Y], E[Y], C[B]; week 20 = E[Y], G[Y], F[B]. Bennaya has B and C at once in weeks 17–18; Yoga has A and D (week 17), D and E (week 19), E and G (week 20).
- Dieter §4.9.1 defines person-weeks as people × elapsed weeks (p.148). CPM (p.151–154) assumes unlimited resources, so a clean critical path does not prove the plan is feasible. A supervisor reading slide 31 can ask "who does what in week 17?" and the slide cannot answer.
- **Fix (pick one and state it):** (a) say that each activity is done at an average intensity below 1 person per owner (give the fraction, e.g. 50%), so effort = 38 × fraction, and add a sentence "beban rata-rata per orang ≤ x%"; or (b) level the resources: A and D slip (they have float 4 and 1), B or C waits for the other. Option (b) does not change the critical path B-E-H-I-J-M-O / C-F-H because A and D carry float, but E (Yoga, critical) must not be double-booked with D: start D earlier or give G to Bennaya. Insert in L7 (Indonesian): "Beban kerja dihitung per orang per minggu; tidak ada anggota yang dijadwalkan lebih dari satu kegiatan penuh dalam minggu yang sama. Total 38 orang-minggu dari kapasitas 32 orang-minggu hanya terpenuhi bila ..." only if (a) is true; otherwise re-plan and recompute the S-curve.

### MAJOR

**M1. Table L6 is not an FMEA in the sense of Dieter §14.5, yet it is the only failure analysis (B300 L6, slide 34).**
- Missing against R16–R18: effect (local, system), cause, Severity/Occurrence/Detection, RPN, corrective action with owner, re-rating. The 10 rows were not derived function by function from M1–M5 (R17 step 1). Categories R19: no human failure (operator presses MODE wrongly; wrong parameter file chosen), no power loss/brown-out of the DevKitC (M5), no OLED/button fault (M4), no Jetson crash or Ethernet loss (I5), no stuck/frozen sensor value except the composition analyser, no region mis-classification, no non-convergence of the Newton step in M2.1.
- **Fix (minimum viable, 20 minutes):** keep the 10 rows, add columns *Efek*, *S*, *O*, *D*, *RPN*, *Tindakan*, with the 1–10 scales of Dieter Tables 14.12–14.14 reworded for this product (S: 1 = tidak terasa operator ... 9 = batas proses terlampaui atau kilang berhenti; 10 = tanpa peringatan, berbahaya; O: 1 = < 10⁻⁶ per jam ... 10 = ≥ 0,5; D: 1 = pasti terdeteksi ... 10 = tak terdeteksi). Ratings are by team consensus and are [ASUMSI] until tested. Draft rows (ratings are proposals for the team to confirm, not source facts):

| Kegagalan | Efek | S | O | D | RPN | Tindakan |
|---|---|---|---|---|---|---|
| Tautan I1 putus/terlambat | Setpoint ditahan; batas bisa terlampaui bila gangguan datang | 6 | 5 | 2 | 60 | BACKUP ≤ 300 ms; T-SP5 |
| Bias sensor ±5% | Batas dilanggar tanpa disadari | 9 | 3 | 7 | 189 | Tambah pemeriksaan silang (lihat M5); T-SP8b |
| Bias sensor ≤ E2 | Biaya naik, batas aman | 3 | 8 | 10 | 240 | Back-off; **tidak ada tindakan** (RPN tinggi hanya karena D) |

  Then add one sentence: "Prioritas tidak ditentukan oleh RPN saja, tetapi oleh severity ≥ 9 lebih dahulu [Dieter, §14.5]." The third row shows the team understands Dieter's own warning (R18). Rename the appendix "Analisis mode kegagalan dan dampaknya (FMEA)" only after the columns exist; otherwise keep the current name and do not say "FMEA" on slide or in speech.

**M2. Corrupted frame: B300 §3.2.1, Tabel L6 and B200 SP5 disagree (B300 §3.2.1, L6; B200 §2.1.5, Tabel 7; slide 34, 24).**
- §3.2.1: AUTO → BACKUP "bila data tidak valid (umur > 200 ms, CRC salah, atau di luar rentang)". B200 SP5 test: "bingkai rusak" must trigger backup, 30 trials. L6 row "Bingkai rusak": "Tolak; BACKUP bila berulang". Without a definition of "berulang" the row contradicts the other two and the test T-SP5 cannot be written.
- **Fix:** choose one. If a single CRC failure is to be tolerated (reasonable at 10% loss tests), change B200 SP5 and §3.2.1 to "tidak valid = umur > 200 ms, atau ≥ 2 bingkai berturut-turut gagal CRC/rentang". Otherwise change L6 to "BACKUP ≤ 300 ms". Then the 10% loss + 1% corrupt test in SP8b must state the expected number of BACKUP entries (at 10% random loss, two consecutive losses occur about once per 100 frames, i.e. about every 10 s; each needs an operator MODE press to return) so that "mode selalu terdefinisi" is a meaningful pass criterion.

**M3. SP5 reliability claim is weak for the one function that must not fail (B200 §2.3.5 Tabel 7; slide 16).**
- "Nol kegagalan dari 30 percobaan per jenis memberi keandalan ≥ 90% pada kepercayaan 95%" (arithmetic correct, 0,905). Dieter §14.4.2 (p.703) quotes design aims of Pf ≈ 10⁻⁴ to 10⁻³ for unstressed applications; 90% means up to 10% of data faults could slip through. The spec statement SP3 reaches 99,9%, SP5 only 90%.
- **Fix:** automate the four fault injections (three are scriptable: late frame, corrupt frame, out-of-range value; cable pull can be a relay on the TX line). With 3.000 injections per type, zero failures give ≥ 99,9% at 95% (0,05^(1/2995) = 0,9990). Insert: "Setiap jenis gangguan disuntikkan secara otomatis ≥ 3.000 kali; nol kegagalan memberi keandalan ≥ 99,9% pada tingkat kepercayaan 95%." Keep 30 manual trials for the cable pull and say so.

**M4. Failure of the controller side is not covered: no time limit on "hold last setpoint", no base-layer timeout (B300 §2.1, §3.2.1, Tabel L6 "Firmware macet"; B200 SP5; slides 20, 24, 34).**
- SP5 only covers *input* data to M3 going bad. If M3 hangs or the I2 link dies, the only protection is "M2.2 menahan setpoint terakhir", but no timeout for M2.2 to notice a missing I2 frame is given (the watchdog of 1 s is inside M3 firmware, which is the thing that has failed). Holding the last setpoint is only safe while disturbances stay as they were; the override selectors live in M3, so during BACKUP the base layer has no protection of the near-active limits (SR suction pressure, SCHX ΔTmin, PR motor power).
- Dieter §14.7 / R20: say which tier is used and what the fail-safe state is. Dieter §14.3.5 (p.698–704): the detection and switching unit is the weak link of a standby system.
- **Fix (Indonesian text for B300 §3.2.1 and L6):** "M2.2 menganggap I2 hilang bila tidak ada bingkai I2 baru selama 3 s dan menahan setpoint terakhir. Bila BACKUP atau I2 hilang berlangsung > T_hold [ASUMSI: 10 menit], M2.2 menggeser setpoint ke himpunan setpoint aman yang dihitung M1 (batas + margin E1) dan menyalakan alarm." Also add the M2.2 side to SP5 (a test: stop I2, measure time until hold) and to Table L6. State which design-for-safety tier BACKUP is (tier 2: protective measure; tier 3: LED/OLED alarm).

**M5. Sensor bias ±5% is the highest-severity mode and is left undetected (B200 §2.1.8, L-table; B300 L6; slides 13, 34).**
- Row: "Tidak selalu terdeteksi; dilaporkan; pencegahan oleh proteksi kilang". Dieter §14.5 (p.707, 709–710): severity 9–10 modes require prompt design attention, and a low RPN does not excuse them (Fig. 14.13). Scope argument (plant protection is outside) is legitimate (R12), but the product has 17 measurements with physical redundancy (three TNG, Pm/Pl pairs, flows) and a model (M2 and M1 share model v10).
- **Fix:** add a cheap plausibility check in M3.1: compare each key measurement with the model-based value from the other measurements and flag deviations above x·e as "data diragukan"; or state it as a known residual risk accepted per ALARP and name who accepts it (supervisor / plant protection). Indonesian: "Bias ±5% pada satu sensor tidak dapat dibedakan dari perubahan proses oleh M3; risiko sisa ini diterima karena proteksi kilang berada di luar lingkup produk (B100), dan dampaknya dilaporkan pada T-SP8b."

**M6. "Zero violation at E2" is true by construction; no margin or repeated-draw evidence (B200 §2.1.2, Tabel 4, L4 SP2; B300 §3.2.4 Tabel 4; slides 10, 17, 33).**
- Back-off is set equal to the error magnitude e of E2 and the simulated random-sign errors also have magnitude e, so a steady-state point at the back-off setpoint cannot violate the limit (the setpoint sits exactly e inside). "23 dari 23 tanpa pelanggaran" therefore mostly confirms the construction, not the design. Evidence that would be informative: the margin to the limit under errors larger than e. Dieter §14.2.6 (p.684) defines the safety factor as capacity/demand: report **how many times e the instrument error can grow before the first violation** (the same simulation, scanning 1,0e to 3e).
- SP2 requires "tunak maupun transien" but L4 reports steady-state simulations only; the transient overshoot depends on the lag/delay parameters of M2.1, which are [ASUMSI] (B200 L3: metal mass and volume assumed).
- Random sign with a **fixed seed per case** (SP2 procedure) is one realisation. Dieter §10.7.3 (Monte Carlo) and §14.2 (probabilistic design) want repeated sampling; the document itself uses the 0,05^(1/n) rule for HIL tests but not for model tests: 23 cases × 1 draw proves only 0,05^(1/23) = 87%.
- **Fix:** in B200 Tabel 4 add: "Setiap kasus D diulang dengan ≥ 100 undian tanda galat (seed berbeda); laporkan jumlah pelanggaran dan margin minimum. Skala galat dinaikkan 1,0 → 1,5 → 2,0 × E2; laporkan faktor galat pertama yang menimbulkan pelanggaran (faktor keselamatan)." Also state in B200 §2.1.2 whether e is a bound or a 2σ/3σ value (Dieter 14.2.7 worst-case vs probabilistic); the instrument data sheets quote a bound.

**M7. SP1 "loss ≤ 0,1%" holds only when the plant equals the design model; the mismatch test reports no loss (B200 SP1, SP8a, L4; B300 Tabel 4; slides 8, 13, 17).**
- L_SOC and L_BO are computed on model v10; the virtual plant of M2 is the same model (M2.1), and H_r, λ and the regions are computed from it. Only SP8a perturbs UA ±10%, ηs, actuator τ, and it checks only "no SP2 violation".
- Dieter §10.2.1 step 9 and p.419: validation = accuracy expected from the model, sensitivity of outputs to inputs; p.453: "model no better than its inputs". Dieter §15.7 step 6: confirming experiment.
- **Fix:** in SP8a also report L_SOC and the active-constraint region chosen for each of the 8 combinations (same runs, little extra work), and add the Indonesian sentence to B200 §2.1.8 target (a): "Kerugian L_SOC pada kasus ketidakpastian dilaporkan; tidak ada target numerik karena struktur kendali dihitung pada model nominal." That prevents a supervisor from reading "0,1%" as a claim about the real plant.

**M8. SP7 is verification, not validation, and the scale check is weaker than the text implies (B200 §2.1.7, L4 "SP7", "Skala"; slides 13, 17).**
- SP7 checks balances, flash consistency, recomputation, and two literature cases. Dieter §10.2.1 asks for comparison with experimental data and a stated accuracy. The constraint "tanpa data kilang" (B100) is a legitimate reason; say it.
- L4 "Skala": 139,52 MW at ηs = 0,82 [ASUMSI] is **9,9% above** 127 MW (Hammerfest, ref. [22]); the bracket 152,9 MW (0,75) and 126,8 MW (0,90) is called "sebanding". The value that matches 127 MW is ηs = 0,90, not the nominal 0,82. A supervisor can ask why the nominal point is not the matching one.
- **Fix:** B200 L4: "Model tidak divalidasi terhadap data kilang (tidak tersedia). Daya poros nominal 139,5 MW terhadap 127 MW acuan (+9,9%); selisih berasal dari ηs [ASUMSI]. Seluruh target SP1 dinyatakan sebagai persen terhadap J_opt model yang sama." Slide 17: add the +9,9% figure.

**M9. Schedule has no float at project level and no risk allowance; two hidden tasks are not in the network (B300 §4, L6, L7; slides 31, 34).**
- Longest path = 16 weeks = the whole EL4091 window (verified). Dieter §4.9 (p.146–147): risk to time must have an acceptable level and be monitored; p.153: critical activities "must be given special management attention". B300 only says A is scheduled early.
- Tasks implied but absent from A–O: L6 last row "rezim diperluas di B400" (phase-pattern extension for the 10 excluded D cases) and §2.2.1 backup-laptop switch if A fails. The 8-hour and 7-day composition tests (T-SP1 komposisi, uji 8 jam) are inside J/M but not sized.
- **Fix:** add a three-line risk list under §4 (for the critical activities E firmware, C virtual plant, J SP1/SP2 tests): risk, trigger, response, e.g. "E terlambat 1 minggu → H dan semua kegiatan sesudahnya mundur 1 minggu; respons: kurangi M3.7 ke versi minimal." State the policy (e.g. SP4b with outsiders L is the only task with large float, so it absorbs slips). Insert the "perluasan rezim fasa" task or state that it is out of scope of EL4091 and moves to the B500 report as a limitation.

**M10. WBS is one level, expressed as actions, with no effort per item; S-curve cannot be reproduced (B300 L7; slide 31).**
- Dieter Table 4.6 (p.148): three levels, outcomes, person-weeks per item. L7 gives six level-1 groups (letters only) and durations in weeks; the owners are in Gambar 6. Effort per activity is never printed, so a reader cannot rebuild "38".
- **Fix:** replace the L7 text by a table: Kode | Hasil (deliverable) | Pendahulu | Durasi (minggu) | Orang | Orang-minggu | ES | LS | Float. Rewrite activity names as outcomes: "Uji waktu hitung model pada Jetson" → "Laporan persentil-99 langkah model (A)"; "Perakitan dan uji papan" → "Papan M4, M5 lulus uji papan (G)". This also makes C1 visible.

**M11. Slide 30 shows numbers that appear in neither B200 nor B300 (slide 30).**
- "rata-rata tanda acak 1,34%" at 0,8 K; bar chart values 3,15% (0,8 K, random sign) and "2 kasus tak layak" at 1,28 K. B300 §3.2.4 and L4 contain 0,4 K (0,81 / 1,54%), 0,6 K (1,14 / 2,29%), 0,8 K (1,48%) and 1,28 K (2,37%) only; B200 L4 same. House rule: every number sourced.
- **Fix:** add the missing values to B300 L4 (one line: "TLNG 0,8 K: L_BO maks 269,1 (1,48%), tanda acak rata-rata 1,34%, maks 3,15%; TLNG 1,28 K: 432,4 (2,37%), 2 kasus tidak layak") or remove them from the slide. Also the conclusion on slide 30 "SP1c terpenuhi sampai 0,8 K" relies on the mean 1,34%, while the max is 3,15% > 2%: say so, because the design reason on the same slide is the max.

### MINOR

**m1. S-curve x-axis is off by one week (B300 Gambar L1; `scurve.png`).** Points are labelled "Akhir minggu ke-" 18 … 33 (16 points) but the project ends at the end of week 32 (Gambar 6, B500 line at 32,5). The 16 points should be 17 … 32. Fix the axis labels and re-render. Also the curve has no "aktual" line (Dieter's Gantt uses a "today" marker, p.147), add "garis aktual diisi saat B400/B500 berjalan" or leave as plan only.

**m2. Table L5: the 18% reserve has no basis (B300 L5; slide 32).** "Cadangan ≈ 18% subtotal" (200.000 / 1.112.200 = 18,0%) is fine as a number but Dieter §16.5 and §18.10 would ask where it comes from. Tie it to named risks: second ESP32 already bought; one PCB respin = 120.000 (one board 10 × 10 cm at 1.200/cm²... three boards are 360.000, i.e. one respin of three boards costs 360.000, more than the reserve). Insert: "Cadangan Rp200.000 menutup ulang pesan satu PCB (Rp120.000) dan penggantian komponen; pesan ulang tiga lembar (Rp360.000) tidak tercakup dan memakai sisa Rp187.800 hanya sebagian."

**m3. Table L5 price basis and age (B300 L5, refs [24],[25] vs [22],[23],[26]).** Sirkuitku and Tokoteknologi prices are dated 29 Okt 2026, the rest 15 Des 2026; PPN, ongkir and price validity are not stated (the line "Pengiriman 150.000" is an allocation, not a quote). Dieter p.789–790: state the basis of quoted prices. Add one sentence: "Harga termasuk PPN bila tercantum di toko; ongkos kirim dialokasikan pada baris Pengiriman." Re-check the two October prices before B400 starts (week 17).

**m4. Cost items likely missing from L5 (B300 L5; slide 32).** Jetson Orin Nano needs power supply, storage and network cable; the 3.3 V UART between Jetson and ESP32 and the USB-serial for I4 may need cables/adaptors; pin headers and jumper wires for TP1–TP4. They may be "milik tim" or inside "Komponen pasif dan konektor"; write that explicitly: "Catu daya, kabel, dan penyimpan Jetson milik tim." Not a certain gap, flagged because Dieter §16 (life-cycle categories, p.819) lists one-time costs such as installation.

**m5. Rounding inconsistency in the error budget (B300 L4; slide 30).** 32,7 USD/jam per MW × 0,16 MW = 5,23, table says 5,4; and the total 131,8 only works with 5,4 (with 5,2 the sum is 131,6, which is also the random-sign mean 131,6). Either e = 0,165 MW or the value is 5,2 and the total 131,6. Check against model v10.

**m6. SP5 time origin (B200 §2.1.5, Tabel 7; B300 §3.2.1; slide 33).** B200: BACKUP within 300 ms "setelah" the data becomes invalid (invalid time = last valid frame + 200 ms). B300/slide 33: "rancangan ≤ 210 ms, batas 300 ms". 210 ms is measured from the last valid frame, 300 ms from the invalid instant. Both pass but the slide compares different origins. Say "≤ 10 ms setelah data tidak valid (≤ 210 ms setelah bingkai valid terakhir), batas 300 ms".

**m7. Sensor drift not modelled (B200 SP8a, L2 E1/E2).** Taguchi inner noise (Dieter p.747: deterioration over time) is absent: E1/E2 are static biases for a 1-hour test; the 7-day composition test uses composition analysers that drift. State in SP8 "drift sensor tidak dimodelkan" as a limitation, or add a ramp of 0,1e per hour to one T-SP8 case.

**m8. Dieter not cited, edition (B300 §1.3, L6, L7; slides 34, 35–37).** FMEA, WBS/CPM and model validation are used without a source for the method ([5] Ford and [21] Lienig are cited for L7). Add: "[x] G. E. Dieter dan L. C. Schmidt, Engineering Design, ed. ke-4. New York: McGraw-Hill, 2009, §4.9, §10.2, §14.5, Bab 16." and cite it on L6 and L7. Use "ed. ke-4" (see header warning).

**m9. Model timing platform (B300 Tabel 4, §2.3).** "Newton rata-rata 12 ms, maksimum 18 ms pada 10 kasus" does not say on which machine; the Jetson criterion is p99 ≤ 50 ms. Add "(laptop pengembangan; diuji ulang pada Jetson, A)".

**m10. B200 §2.3 formula typography.** The text extraction shows "0,051/n" for the confidence bound; slide 15 writes "0,05 pangkat 1/n". Check the PDF renders as 0,05^(1/n) (superscript) so nobody reads "0,051 divided by n".

---

## 5. Do not change

- **Error-budget method** (B300 §3.2.4, L4; slide 30): λᵢeᵢ from IPOPT multipliers (Dieter §15.8.1 Lagrange multipliers), compared with simulation, with the sensitivity to the T_LNG error (0,4 / 0,6 / 0,8 / 1,28 K) and a design rule that leaves margin. Arithmetic checks out. This answers the "back-off" question better than the textbook requires.
- **Multi-start optimisation** (30 starting points to J_opt, SP1/SP7): suits a local solver (Dieter §15.8, global vs local).
- **Confidence-bound statement** for hardware tests (B200 §2.3; SP3: 3.600 commands, 99,9%): correct and consistent with Dieter §14.3.
- **Model boundary, validity range and exclusions** (10 of 33 D cases, capacity 107,8%, Tabel L6 last row): matches Dieter §10.2.1 steps 3, 6 and p.419.
- **CPM** (B300 §4, L7): float/critical path recomputed and correct; milestones B400/B500 on the Gantt. Keep "A in week 1 despite float 4" rationale.
- **Cost arithmetic** (L5): sum, margin, PCB price. Keep vendor-and-date columns.
- **SP8a 2³ corner design** (UA ±10%, ηs 0,75/0,90, actuator 0,5×/2×): a full-factorial robustness design in the sense of Dieter §15.7.
- **INIT never enters AUTO directly; BACKUP returns to MANUAL only after 1 s valid data and a key press** (B300 §3.2.1): consistent with Dieter §14.7.2 "easier to use safely than unsafely".
- **Tabel L6 content itself** (deteksi / respons / uji link to T-SP): keep these three columns when adding S/O/D (M1).

---

## 6. Questions a supervisor could ask, given this source

| # | Question | Answered by | Verdict |
|---|---|---|---|
| 1 | "Is slide 34 an FMEA? Where are severity and occurrence?" | Slide 34 shows Deteksi, Respons, Uji only | **No**: fix M1 |
| 2 | "Which failure is worst and what do you do about it?" | Slide 34 row "Bias ±5%": "dilaporkan" | Weak: M5 |
| 3 | "What happens if the ESP32 itself hangs? How long does the base layer hold, and is it safe?" | Slide 34 "Watchdog 1 s, restart ke INIT"; nothing on duration | Not answered: M4 |
| 4 | "How many of the 30 trials for SP5 are enough? What reliability is that?" | Slide 16: ≥ 90% | Answered, but weak: M3 |
| 5 | "Zero violations at E2: is that a result or just your setting the back-off equal to the error?" | Slide 10, 17, 33 | Not answered: M6 |
| 6 | "Your plant is the same model you optimised on. What if the plant is 10% off?" | Slide 13 (SP8a) says no violation; no loss | Partly: M7 |
| 7 | "Your model gives 139,5 MW against 127 MW at Hammerfest. Why trust it?" | Slide 17 "sebanding" | Partly: M8 |
| 8 | "Two people, 38 person-weeks in 16 weeks?" | Slide 31 shows 38 but not the load per person | **Not answered**: C1 |
| 9 | "What if firmware slips a week?" | Slide 31 says critical path only | Not answered: M9 |
| 10 | "Where does 0,4 K come from, and what instrument gives it?" | Slide 30: [ASUMSI, B400], class B at −196 °C gives 1,28 K | Answered honestly; fine |
| 11 | "What if the PCB must be respun? Is Rp187.800 enough?" | Slide 32 | Not answered: m2 |
| 12 | "Where does 1,34% / 3,15% on slide 30 come from?" | Not in B200/B300 | Not answered: M11 |
| 13 | "What is the difference between a corrupted frame and a stale frame in your state machine?" | Slide 24 (CRC → BACKUP) vs slide 34 ("bila berulang") | Contradictory: M2 |
| 14 | "How do you know the 7-day composition result is right if the analyser drifts?" | B300 M3.7 holds last value on freeze | Partly: m7 |
| 15 | "Why a quasi-steady model for a transient limit test?" | Tabel 4 row "Model kilang di M2" with timing 12/18 ms; slide 29 | Answered (reason given); add that transient results depend on [ASUMSI] lags (M6) |

**Counts: CRITICAL 1 / MAJOR 11 / MINOR 10**

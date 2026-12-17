# Consolidated issue register — B200-002, B300-001, slides (17 Dec 2026)

_Partial: decisions cover only PPA03, PPA04 and DIETER-A._

Decision: A = accept, A* = accept with changes (see note), S = skip (reason). Where: B2 = B200, B3 = B300, SL = slides.

## PPA03 (solution determination, AHP)
| ID | Sev | Where | Decision |
|---|---|---|---|
| P3-M1 | MAJ | SL ahp; B3 L2 | A: new slide with the 5×5 matrix, Saaty scale, λ, CI, RI, CR; scale line for scores 1–5 |
| P3-M2 | MAJ | B3 Tabel 1; SL ahp | A: weights with three decimals (0,298 …), note "total dari bobot tiga desimal" |
| P3-M3 | MAJ | B3 Tabel 1; SL ahp | A: a reason for every score that differs |
| P3-M4 | MAJ | B3 §2.1–2.2 | A*: criteria from B200 before comparison; concept table of two design choices; check B100 alternatives first |
| P3-M5 | MAJ | B3 §2.2 | A: normalised scores give the same ranking (compute) |
| P3-m1 | min | B3 §2.2.2; SL | A: compute crossover exactly; state proportional rescaling |
| P3-m2 | min | B3 L2 | A: one-line reason per matrix row |
| P3-m3 | min | SL ahp | A: cite Ford & Coulston AHP appendix with Saaty |
| P3-m4 | min | B3 §2.2.2 | A: review against N2, N3, SP5 |
| P3-m5 | min | B2 §2 | merged with DA-M1 |

## PPA04 (financial)
| ID | Sev | Where | Decision |
|---|---|---|---|
| P4-M1 | MAJ | B2 §2.1/L2; SL | A*: "nilai bagi pemilik" against model baselines (fixed structure, design composition), USD/tahun at 8.760 h [ASUMSI]; say model-based, not plant data |
| P4-M2 | MAJ | B2 L2 | A: note reconciling B100 break-even basis |
| P4-M3 | MAJ | B2 L2 | A*: 9 USD/MMBtu = supervisor's instruction (komunikasi pribadi, Nov 2026); HHV/LHV 1,109 [ASUMSI]; CO2 price stays [ASUMSI skenario]; % targets independent of price |
| P4-M4 | MAJ | SL sejak-monev; B3 L5 | A: cash Rp1.110.000 → Rp1.312.200 (+ESP32 cadangan, OLED, penganalisis logika = Rp202.200) |
| P4-M5 | MAJ | B3 L5 | A: NRE note (38 orang-minggu × 10 jam × Rp50.000 = Rp19,0 juta, nilai bayangan) + perangkat milik tim Rp4,00 juta (B100) |
| P4-M6 | MAJ | B3 L5; SL biaya | A*: column "Total (Rp)", subtotal row, lump rows marked batas belanja; PCB ordering before week 17; no lead-time column |
| P4-m1 | min | B3 L4; SL anggaran | A: LR motor e = 0,165 MW |
| P4-m2 | min | B3 L5 | A: contingency phrase |
| P4-m6 | min | B2 §1.1 | A: 130,59 USD/jam and 0,49 t CO2/jam per MW |

## DIETER-A (ch. 1–3, 5.8, 17)
| ID | Sev | Where | Decision |
|---|---|---|---|
| DA-M1 | MAJ | B2 §2.1; SL | A: "Standar dan batas penggunaan" (prototype on virtual plant; not a SIS; IEC 61508/61511 not applied; standards used: IEEE 1233, IEC 60034-1, IEC 60751, CRC-16) |
| DA-M2 | MAJ | B2 Tabel 1; SL | A: Kano class per need (N2, N3 syarat gugur/expecter; N1 spoken; N4 spoken; N5 unspoken) |
| DA-M3 | MAJ | B2 Tabel 1, 2 | A: "Karakteristik produk" → "Fungsi produk"; line on measurable targets |
| DA-M4 | MAJ | B2 §2.1 | A: users, environment, foreseeable misuse paragraph |
| DA-m1 | min | B2 Tabel 2; SL tabel-spek | A: footnote on ≤/≥ direction |
| DA-m2 | min | B3 §4; SL jadwal | A: design reviews (konsep now, antara wk 22, akhir wk 32) as proposal |
| DA-m3 | min | B2 §2.1 | A: life-cycle line |
| DA-m4 | min | B2 §2.1 | A: benchmark sentence (fixed structure feasible in 19/23) |
| DA-m6 | min | SL notes | A: "Kano must have" → "syarat gugur (expecter)" |

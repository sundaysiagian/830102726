# Equipment 1 — Feed gas seawater cooler (finished example)

Files: `seawatercooler-1 to 12.pdf` (clean), `seawatercooler-1 to 12 (panduan).pdf` (presentation order), `seawatercooler-1 to 12.tex`, `naskah-presentasi.pdf` (script), `code/` (Python: `model_v2.py` model, `steps9_12.py` contour + IPOPT, `soc_fair.py` SOC test).

This README repeats the PDF's last page in plain text, for readers who cannot open PDFs.

## Summary of every number used and its status (Ringkasan angka dan asumsi)
Status: **Terkonfirmasi** = a source quote matches the number and its use; **Sebagian** = a source exists but for another unit, plant or context, or the number is computed from an unconfirmed one; **Belum** = no source, our choice.

| No | Quantity | Value | Status | Source or basis |
|---|---|---|---|---|
| 1 | Komposisi gas N_2/CH_4/C_2H_6/C_3H_8 | 2,75 / 88,8 / 5,7 / 2,75 % mol | Sebagian | Jensen & Skogestad (2006, hlm. 1569). Nilai model mereka, bukan pengukuran Hammerfest. |
| 2 | Laju gas | 1000 mol/s | Sebagian | Jensen & Skogestad (2006, hlm. 1569), laju nominal model. |
| 3 | Tekanan gas keluar | 61,5 bar | Sebagian | Jensen & Skogestad (2006, hlm. 1569): tekanan umpan setelah pretreatment. Kami pakai sebagai tekanan keluar cooler. |
| 4 | Delta P gas | 0,5 bar | Sebagian | Jensen & Skogestad (2006, hlm. 1570), untuk SW cooler di jalur refrigeran. Pengaruh ke Q 0,55 %. |
| 5 | Suhu gas masuk | 40 °C | Belum | Tidak ada sumber. Diuji sebagai disturbance 35--45 °C. |
| 6 | Suhu gas keluar (desain) | 13 °C | Terkonfirmasi | Statoil (2001). Jensen & Skogestad memakai 11 °C. |
| 7 | Suhu air laut masuk | 5 °C | Terkonfirmasi | OGJ (2007), intake di kedalaman 80 m. |
| 8 | Suhu air laut, kasus dingin | 4 °C | Terkonfirmasi | Rian dkk. (2006). |
| 9 | c_p air laut | 3995 J/kg·K | Terkonfirmasi | Sharqawy dkk. (2010), lewat CoolProp. |
| 10 | Steady state, lumped, counter-current | -- | Sebagian | Struktur dari Seborg dkk. (Tabel 2.1) dan Verheyleweghen (2015, §3.1.2). LMTD vs 2000 segmen: UA beda 0,5 %. Arah aliran alat asli belum diketahui. |
| 11 | Persamaan keadaan gas | Peng--Robinson | Terkonfirmasi | Dicek ke GERG-2008: Delta h beda 0,04 %. |
| 12 | Satu fasa | cricondentherm -46 °C | Terkonfirmasi | CoolProp, GERG-2008. |
| 13 | Tanpa heat loss | -- | Belum | Asumsi model. Cooler bekerja di 5--40 °C, dekat suhu lingkungan. |
| 14 | U dan A konstan | -- | Belum | Asumsi model. Fouling diuji sebagai UA -10 %. |
| 15 | Kenaikan suhu air laut desain | 8,6 K | Belum | Pilihan kami. Untuk 5--10 K, UA bergeser 75--84 kW/K. |
| 16 | UA | 80,9 kW/K | Belum | Dihitung dari no. 5, 6, dan 15. |
| 17 | Rentang disturbance | air laut 4--8 °C, gas 35--45 °C, laju 90--110 %, UA -10 % | Belum | Pilihan kami. |
| 18 | Head pompa air laut | 55 m | Sebagian | Coyle & Patel (2005): 50--60 m untuk kilang LNG secara umum. |
| 19 | Efisiensi pompa | 0,75 | Sebagian | Data Hammerfest (43 000 m^3/jam, lima pompa 2,7 MW) memberi 0,6--0,8. |
| 20 | k_plant | 6,99 kW/K | Sebagian | Dari model kilang kami (umpan 9 to 17 °C). Dicek kasar dengan COP 6,7 dan Brodal dkk. (2019). |
| 21 | C1: T_so maksimum | 15 °C | Terkonfirmasi | SFT (2004), kondisi 3.4. |
| 22 | Suhu refrigeran di ujung hangat NG precooler (C2) | 7,59 °C | Sebagian | Titik embun PR pada 6,45 bar + superheat 10 K (Jensen & Skogestad 2006). Tekanan 6,45 bar dari model kami. |
| 23 | Pinch minimum (C2) | 3 K | Sebagian | Brodal dkk. (2019, Tabel 4); ALPEMA 1--3 K. Untuk heat exchanger lain. |
| 24 | Kecepatan air laut di tube (C3) | 1,5--4,9 m/s | Sebagian | IOGP S-614 untuk titanium. Material titanium belum dipastikan. |
| 25 | Kecepatan desain -> batas ṁ (C3) | 2,5 m/s -> 21,8--71,2 kg/s | Belum | Pilihan kami. |
| 26 | Error sensor untuk back-off | pm0,5 K | Belum | Pilihan kami. |

Most important to check: no. 5 (gas inlet temperature) decides whether C1 is active in almost every case; no. 15 and 25 set UA and the seawater flow limits.

## Results in one paragraph
Nominal optimum: seawater flow 30.78 kg/s, J* 24.71 kW, gas outlet 13.37 °C, seawater outlet 15.00 °C (constraint C1 active). IPOPT agrees with a 600-point grid within 0.073 kg/s. SOC over 36 disturbance cases: control the seawater outlet temperature at 14.5 °C (0.5 K back-off): mean loss 0.79 kW, worst 4.75 kW, no violations.

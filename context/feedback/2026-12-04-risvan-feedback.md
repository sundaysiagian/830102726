# Pak Risvan, feedback on equipment 1 (feed gas seawater cooler), Fri 4 Dec 2026

Verbatim as typed by Bennaya right after the meeting (Indonesian). The supervisor was very satisfied
with equipment 1 (`equipment/01-seawater-cooler/`): its format and method are the reference for
every later equipment and for the plantwide model. English reading of each line: CONTEXT.md §4 (and context/history/HANDOFF-2026-12-15.md section 5).

"Risvan was super satisfied. Here are the feedbacks:"

* MV nya kalau ga air laut, flow gas in juga bisa
* MV kebanyakan laju feed gas
* AIr laut jadi disturbance, karena kondisi lingkungan
* Untuk contour map, dipetakan terhadap Tso. Pemetaan/limitasi constraint map: terhadap masing-masing constraint; terhadap cost function ada 3 garis terhadap constraint; C1 C2 C3 pada grafik cost function (kalo bisa C4), semua di satu grafik yg sama
* Bagaimana mengontrol suhu air laut? Ga bisa. Suhu air laut sekarang CV, realistis emgnnya? Consider jadi disturbance aja
* Kalau suhu gas yang masuk liquefaction, itu mengendalikan flow ke seawater cooler
* Harus diadjust scenarionya
* Abis bandingin pakai solver dengan SOC, apakah masih pakai solver? Ternyata engga
* Hampir ga ada unconstrained optimisation. Selalu hampir yg terjadi di lapangan adalah constrained optimisation
* PID dari active constraint control maka performa optimal.
* SOC so far sangat bagus, kalau ada gangguan dikit, pasti loss yang bisa diprediksi
* Pak Iyas
* Sekarang pake model steady state, nanti pakai dynamic model. Bikin sederhana aja, lait mass balance, kalau udah bikin
* Ada banyak, SIMC (Simple Internal Model Control), SimTuning Rule, Ziegler-Nichols
* Abis udah, equipment berikutnya (HX complex double stage)
* Kalau dua sistem, biar bisa ditambahin, ahrus linear. Kalau variablenya udah diturunin ga ilang, dilihat cost function pertama plus kedua, ada ngga variabel yg kedua masuk ke sistem pertama? Kalau ga ilang, berarti bikin cost function baru

## Ratio control, verbatim (27 Nov 2026, also in 2026-11-27-risvan-progress-report.md)

"ada ratio controlnya disitu, berapa banyak flow dari subcooling berapa banyak flow dari natural gas harus ada rationya ada ratio control disitu. Dibuat raito control dengan buka tutup valve, banyak designnya, ada yg designnya yg dijaga 50-50, biasanya valvenya satu flow"

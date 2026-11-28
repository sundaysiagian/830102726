# Pak Risvan, progress report 27 Nov 2026 (19:00–20:00)

Notes typed by the team during and right after the meeting (Indonesian, as received).
Status of each point: context/decisions.md and context/plan-2026-11-28.md.

## On the P&ID and model scope
- distillation column scrub column di kiri bawah takeout aja
- nitrogen removal column takeout aja
- komponen nitrogen removal ditakeout, apapun komponen dari subcooling dikeluarkan
- output dari nitrogen removal itu yang kita cari productnya
- memodelkan distillation column itu susah
- di model matematisnya ada dua heat exchangers bukan satu
- waktu memodelkan ngerti apa yang dimodelin
- 2 heat exchangers dengan 3 cold streams
- separasinya pake flash separator, jadi punya perbandingan vapor sama liquid, nanti vapornya kemana liquidnya kemana
- dikasih note biar ga ada vapor
- light gas masuk ke dalam subcooling
- merah itu subcooling refrigerant
- ada ratio controlnya disitu, berapa banyak flow dari subcooling berapa banyak flow dari natural gas harus ada rationya ada ratio control disitu. Dibuat ratio control dengan buka tutup valve, banyak designnya, ada yg designnya yg dijaga 50-50, biasanya valvenya satu flow
- diperjelas ratio controlnya
- satu lg dari system 27 di precooling line
- bukan "PR from system 27", tp "from system 27"
- warnanya jangan biru juga yg from system 27 karena dia component yg lain, komposisi yg berbeda drpd precooling. Dibuat ratio control designnya disini
- Total 3 ratio controls:
  1. at the Liquefaction SWHE (before LIQ) – img/2026-11-27-ratio-controls-swhe.png
  2. at the Subcooling SWHE (before SUB) – same image
  3. "from system 27" into the precooling line – img/2026-11-27-from-system-27.png

## On equipment modelling
- Angkanya berapa masuknya berapa keluarannya berapa
- hrs punya masing2 persamaan matematika utk tiap equipment dan parameternya
- Pressure mapping, temperature mapping, heat mapping
- Buka librarynya dan pastiin kt bener bener tau apa yg kt pake
- Bagaimana kalian mengerjakannya
- Khawatirnya kt ga se pemahaman
- Item per item parameternya apa. Heat exchanger: inputnya apa outputnya apa, di dalam terjadi apa
- Di kilang mungkin ga angkanya (yang) direkomendasikan
- Masukin ke pnid-nya semua variabel kontrolnya Skogestad

## On static vs dynamic
- Kalo ada differential terhadap waktu dia dynamic model
- Static proportional aja. Kalo mau pake PID tuning harus punya dynamic model
- Bikin static model utk paham sistemnya
- Dynamic model dilihat dr mdot; di mass balance mdot-nya dijadiin nol kalau static
- Titik optimasi ga perlu dynamic model: steady state optimization

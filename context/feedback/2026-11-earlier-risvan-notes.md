# Pak Risvan, feedback before the 27 Nov 2026 progress report

Raw notes taken by the team (Indonesian), filed as received. Status of each point: see context/decisions.md.

- bikin gantt chart
- yang pertama ditampilkan goalnya dulu, sebenernya yang mau dicapai apa
- fungsi objektifnya dulu yang ditampilkan, sebenernya mau ngapain sih
- goalnya itu definisi dari fungsi objektif
- fungsi objektif yang dibuat, sudah benar, ngikutin dari skogestad dan Jensen. ada sedikit improvement, karena yang dibuat tidak sesuai yang ada di lapangan
- kita pada dasarnya mendapatkan energi, atau mengoperasikan kompresor, dengan energi yang dihasilkan gas turbin generator. gas turbin generator perlu GAS biar dia dapat menghasilkan listrik. gasnya kita gunakan dari gas yang sudah diproses sendiri. artinya, Ketika menggunakan gas internal, untuk 
- gas harganya 9 dolar per mbtu. kalua di industry MMBtu
- kalua menggunakan mw nya, tunjukkan konversi MMBtu nya, biar konversinya ada biar dia lebih paham. supaya capturenya lebih mudah
- memang ada elektrifikasi, kita memang mendapatkan supply listrik dari mainland, tapi itu limited, Ketika menggunakan gas turbine generator, harus bayar komisi utk co2 yang kita produksi. ada penalty di fungsi objektifnya. untuk pertama, anggap dulu belum ada supply listrik dari mainland, sangat beneficial secara profit. supply listrik dr mainland nol-kan dulu, tidak ada supply listrik dari mainland
- flowsheet: kita mengoptimasikan apa, mengoptimasikan proses LIKUEFAKSI gas. baru masuk ke flowsheet. tapi ada yang perlu diadjust. karena skogestad dan Jensen dari academia, ada beberapa design yang tidak sesuai yang ada di practical, makanya mau diupdate sedikit
	- gas umpannya sendiri, Sebagian diputar untuk precooling, liquefaction, dan subcooling. di skogestad dan Jensen, gas umpannya satu line doang, pada kenyataannya tidak spt itu. Sebagian diputar ke precooling, liq, dan sub. 
	- kita ga bicara heavy hydrocarbon removal
	- yang akan masuk ke process likuefaksi, adalah yang ringan, warna kuning. lalu dia masuk ke heat exchangers, kalua kita bandingkan sama drawing dari skogestad, NG1B(?)
	- biru precooling
	- kita punya line precooling, both mendinginkan gas dari feed juga mendinginkan gas subcooling dan liquefaction, kemudian feed LNG-nya masuk ke liquefaction heat exchangers (HX), disini, gasnya didinginkan oleh liquefaction gas dan subcooling gas, nanti feedgas nya akan berubah komposisinya SETELAH melewati liquefaction heater atau heat exchangers. warnanya berubah jadi orange karena ada perubahan komposisi. kemudian, yang ffeednya ini masuk ke turbin expander, baru ke nitrogen removal. 
	- ada ratio controller yang memisahkan gas ini
	- Sebagian dari precooling, Sebagian itu keluaran dari product LNG-nya masuk jadi precooling gas. jadi ada ratio controlnya disitu, harus dipisah. 
	- untuk liquefaction itu merah, setelah output liquefaction, jadi source dari liquefaction, jadi HX101 HX102 itu equal dengan (di jensen-skogestad) NG2. feedgas, yang kuning, Sebagian mensupply input untuk liquefaction gas
	- jadi nanti ada ratio control disini
	- MERAH subcooling
	- UNGU liquefaction dari NG2, subcooling dari NG3 . ada
	- BLUE precooling
	- ada ratio control di kanan Bawah somewhere downt there (system 25, di system 27 itu lebih gede lagi)
	- output dari feed gas, Sebagian masuk jadi precooling liquid (gas)
	- 




- yang diharapkan, kalian punya modelnya, modelnya itu harapannya continuous bukan discrete, lalu kalian petakan, semacam contour map ijo merah, Ketika bicara local optimal dan global optimal, kita gabisa kalua gaada contour map
- nanti keliatan jatuhnya di local optimal mana dan di gobal optimal mana
- ipOPT, kalua terbiasa dengan user interface casadi, coba pake casadi, solvernya ipOPT, itu cukup bagus, kalian bikin modelnya, masukin ke dalam solver, akalu kalian memilih initial confitionnya disini, kalian beruntung bisa masuk ke global optimal, kalua masuk di initial condition yang, harus dicek, cara mengeceknya harus generate countermapnya dari odel yang ada. apa itu loss function
- scenario based tidak mengidentifikasi global optimum yang kita cari. baca lagi apa itu SoC papernya skogestad itu bagus banget, bisa kalian pahami
- BUKA LAGI RECORDINGNYA
- kenapa ga dibuat equation dan diput sebagai constraint? nanti optimizernya lebih akurat, karena kalua misalnya audit titiknya belakangan, nanti bisa salah di dalam system optimasinya. 
- untuk standar pake 0.1 aja dulu. untuk dioptimasi di optimizer. dilakukan di optimizer
- belajar lagi apa itu atau cara melakukan optimization formulation, dipelajari biar lebih paham, jadi action2 yang belakang yang tidak perlu bisa dilakukan optimizer, tidak perlu dimasukkan di algoritma

- apa itu optimization, self optimization control, apa yang dilakukan agak melenceng jauh sebenernya. pahami betul, apa itu formulasi optimisasi, apa itu self optimizing control, apa itu rto, presentasinya biasakan ikutin alur teknikal engineering dulu, saya pahamk kalua misalnya mau pitching, keluarin result2 untuk menarik stakeholder, tapi kalua kita untuk tugas akhir, secara akademis penting untuk dipahami, goal kita apa, metodenya apa, problemnya apa, metodenya apa. runutnya: goal, problem, metode, hasil. kalua nulis tesis, tugas akhir, paper, urutannya abstrak, problemnya apa atau goalnya apa, masalahnya apa, solusinya apa, hasilnya apa, baru konklus
- lebih banyak saran saya, keliatannya lebih banyak graphical information daripada table, karena table itu susah dibaca, karena biasanya kalua table satu slide itu tiga angka aja, ga sampe banyak gitu. kalua grafik itu kalua dikasih legendnya, definisi caretsiannya, orang bisa paham banyak informasi, terutama orang akademis. terus Waktu mendefinisikan problem, tampilkan apamasalahnya. jelaskan kilangnya seprti apa. kompresor gunanya apa, heat exchanger gunanay, . kae dia presentasi lagi , pastikan nanti pnendek2. jelaskan lebih detai, untuk memastikan bener2 paham, kalua menjelaskan kurang tepat, malah nanti diserang sama sama pengujinya. karena fundamentalnya dikuatin dulu. 
- kemaren udah liat presentasi equation kompresor dsbnya, tapi equipment berbda, pengen liat presenasi memahami, di dalam lng system ini, equipment2 ini gunanya apa. konsekuensinya dari input kemudian dari input output satu equipment itu apa. missal matten majority, Ketika dipanasin, misalnya inputnya berupa liquid, Ketika dipanasin dua fasa vapor dan liquid, harus bisa jelasin. jadi batasan2 tambahan secara fisik. apakah kompresor2 bisa mengkompresor, kalo ga rusak. ada limitasi. berarti kalian juga harus liat, di setiap line nya, fasanya seperti apa, dicek. batasna perubahan fasa seperti apa. perubahan fasa, tergantung dari komposisinya. Ketika komposisnya beruah karena adjustment ratio control, komposisi fasanya berubah juga, limitnya buerbah juga. 
- terus harus bisa ditampilkan apakah dia heating constraint atau engga, kapan dia berubah fasa, di suhu berapa, misalnya heaternya kita feed daripada seawaternya beurbah kyk mana perubahannya harus dianalisi
- nanti kalua problemmnya uda jelas, pahami fundamental fisiknya, building equipmentnya itu ngga akan sulit, karena kan dulu di elektro kalo udah dapat logicnya gampang masukinnya, tinggal download sebenernya
- pahami betul2 fisikanya, metodenya 
- 
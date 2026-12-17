# Catatan presentasi B200–B300, 17 Des 2026 (10:00 WIB, daring, pembimbing akademik)

Dicatat tim selama presentasi; disalin apa adanya. Deck yang dipresentasikan: `submissions/b200-b300-slides-17des.pptx`.

- dari b100 disampaikan lagi, dari formulasi masalahnya dilampirkan lagi, constraint, alternatif solusi. jadi dari b100 tiga itu minimal ada lagi. formulasi masalah, needs, analisis constraint, dan allternatif pemilihan solusi. itu maksimal 5 slide, jadi ga terlalu bahas
- spesifikasinya masih alat yang ingin dirancang, kalo diliat masih kerugian biaya dan lain lain, ga spesifikasi alatnya, kalo spesifikasi biaya operasi itu susah mengujinya, harus ke sana, harus nunggu sehingga baru dapat, spesifikasi ini alat yang ingin dirancang, misal sistem kendali, akurasinya berapa, sampling ratenya berapa, errornya berapa
- Kalo biaya operasi, susahmemverifikasinya
- SP1 ditaro di belakang, karena ngitung kerugiannya jadi susah
- SP1 itu estimasi dampak dari alat yang kami bikin, estimasinya bisa menghemat biaya sekian sekian. sebelum itu, alatnya dulu kayak gimana, nguji komponen2nya gimana
- spesifikasi harga itu udah salah, alat yang sama di perusahaan yang beda hasilnya bisa beda. SOP-nya perusahaan tersebut bisa berbeda
- alat penghemat bensin, diklaim bisa menghemat 50rb rupiah per pemakaian itu bisa beda
- sebagai tambahan diskusi aja kalau ada spek harga, jangan dimauskin ke sini. hasil, bukan spek
- kalo spek amannya kasih range, range besarnya aja. misal SP7, selisih neraca massa <=0.1%. kenapa ga <=5%?
- spek disini akan ditagih, seandainya dituliskan spek terbaik, itu memberatkan karena memang speknya harus bagus dan melalui riset yang beneran dan llama. jadi jangan langsung ngikutin standar industri
- alat yang dirancang ga bisa ngikutin spek industri, karena ga ada budgetnya, kalau mau ikut spek industri itu jauh di atas prototype, dari komponen, sensor, algoritma. paling atas SP7 itu spek industri dan militer (di atas spek konsumen)
- alat yang dipake itu prototype TA yang jauh di bawahnya
- khawatirnya nanti kalau meleset dikit, tapi diitung sebagai kegagalan
- alat kami bukan untuk diaplikasikan langsung, kami bikin alat bukan model, jadi harus dibedakan antara risetnya pak risvan dengan alat prototype kami
- dibedain pak risvan dengan kami, karena beliau simulasi
- kita mengamankan dari sisi administrasi dan penilaian, dan ada sisi lain yaitu motivasi. kalau motivasinya dapat sebaik mungkin, itu boleh. tapi ketika menuliskan di buku TA-nya, jangan spt itu. karena backfire ke kita sendiri. kita ingin menyelamatkan dari segi penilaian. kalau terlalu strict, tepat, berat, kalau ga sesuai, sayang.
- Kalau aim-nya, speknya diturunin jadi <=5%, itu kan berapa kali lipatnya, tapi kalau ingin ngejar di bawah 0.1% boleh. yang penting bisa tercapai. nanti pengujiannya di air laut 9oC, jadi kalau meleset dikit itu ga boleh. angka yang dimasukkan harus persis yang diuji.
- jadi misal SP8b-c, jangan pakai angka pasti 9oC, misal kasih range 8-10oC
- bikin dua versi, utk Pak Risvan yang dikejar/ideal, dan satu lagi untuk TA
- tiap satu spek itu satu baris aja, jangan digabung SP8b-c. satu spek itu satu angka/baris, jangan digabung-gabung
- "pengendali harus mengurangi gas masuk", HARUS nya itu berapa persen? harus pake kata-kata yang kuantitatif
- model kilang hanya "sanggup"sekitar 107.8%, sanggup apa? sanggup berjalan, beroperasi, atau apa? siapa yang minta 110%? kata-katanya diperbaiki
- data hilang itu ga nyambung sama atasnya, tapi udah ga nyambung ama atasnya. harus dipisah speknya
- ukuran, dimensi, berat, sumber dayanya berapa, portable atau engga. bendanya apa masih ga jelas
- ekspektasi TA Capstone ini ada barang hardwarenya, jadi jangan sampe hanya software saja ga ada barang hardwarenya
- harus dijelaskan bahwa kilangnya dimodelkan dan hardwarenya itu controllernya
- karena prototype, jadi ga bisa ngikutin standar industry, apalagi harus presisi. ambil beberapa spek yang kira2 bisa dipenuhi, itu aja yang dipenuhi. kalua merancang system kendali, itu harus ada overshoot, dan variabel2 kendali semua. itu harus masuk di spek
- judulnya system kendali, bukan variable kendali
- jangan focus ke SOC nya, tapi focus ke bikin system kendalinya
- kayak suhu air laut, system kendali itu disturbance, bukan termasuk variable kendali
- sederhanakan aja plantnya, ga perlu rumit rumit. bikin model sederhan dari plant
- jangan computer biasa, tapi ada embedded yang mengirimkan data kilang atau modelnya. yang penting ada hardwarenya
- datanya di panahnya, kotaknya sistemnya

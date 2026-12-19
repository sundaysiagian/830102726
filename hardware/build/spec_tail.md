
## Perkiraan dampak (bukan spesifikasi)

Bagian ini memperkirakan nilai yang dapat ditunjukkan test bench. Angkanya berasal dari model v10, bukan dari kilang,
dan tidak diuji sebagai spesifikasi.

| Besaran | Nilai dari model | Sumber |
|---|---|---|
| Biaya terendah nominal J* | 18.219,95 USD/jam | [9] |
| Rugi SOC karena noise ukur, error instrumen | rerata 0,20, maksimum 0,65 USD/jam | [9] soc_robust_design |
| Rugi karena jarak aman (back-off) saja, error instrumen, T_LNG 0,4 K | maksimum 147,9 USD/jam (0,81%) | [9] |
| Rugi back-off + error ukur acak, T_LNG 0,4 K | maksimum 281,4 USD/jam (1,54%) | [9], decisions 16 Des. |
| Rugi total, tanda error acak, T_LNG 0,6 K | maksimum 417,2 USD/jam (2,29%) | [9], decisions 16 Des. |
| Selisih komposisi refrigeran optimum bersama | 163,25 USD/jam (0,90%) | [9], equipment/06 |

Cara membacanya: bila alat uji menunjukkan bahwa rantai sinyal fisik berperilaku seperti error T_LNG 0,6 K, bukan 0,4 K,
selisih kerugian terburuk sekitar 136 USD/jam. Pada 8.000 jam operasi per tahun [ASUMSI] itu setara ≈ 1,09 juta USD per
tahun. Angka ini ilustrasi skala, bukan klaim penghematan kilang.

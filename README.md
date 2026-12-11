# Learning analytics LMS dan SRL: kode dan hasil agregat

Repositori ini berisi kode dan hasil agregat untuk artikel "Learning Analytics of LMS Activity Patterns and Exploratory Behavioural Profiles of Students in Blended Learning". Data per mahasiswa tidak disertakan.

## Isi

- `code/table13_pipeline.py`: menghitung korelasi SRL dengan total actions (Tabel 13) dari log LMS mentah dan survei. Skrip ini masih memuat `GLOB_DIR` yang harus disesuaikan.
- `results/table13_total_actions.csv`: hasil Tabel 13 yang dihasilkan skrip (n = 160).
- `results/korelasi_srl_ess_ipk.csv`: korelasi agregat (n, r, p, rho, p_rho) antara skor SRL dan indikator LMS, ESS, dan IPK.
- `results/figures/`: figur 2 sampai 5. Figur 3 menampilkan titik-titik per mahasiswa tanpa identifier.
- `docs/verifikasi_tabel13_pseudonimisasi.md`: catatan verifikasi Tabel 13 dan status pseudonimisasi.

## Yang tidak disertakan dan alasannya

- Data mentah (workbook log, survei, nilai UTS/UAS/tugas) dan semua file turunan per mahasiswa. File ini memuat NIM, dan izin penggunaan dari LPPM serta prosedur persetujuan responden belum terkonfirmasi.
- Notebook dengan output. Output-nya memuat NIM.
- Naskah dan PDF jurnal. PDF adalah hak cipta penerbit.

## Status yang perlu diketahui

- Pseudonimisasi: klaim HMAC-SHA256 pada naskah belum didukung oleh pipeline ini. NIM dipakai langsung untuk penggabungan data. Detail ada di `docs/`.
- Tabel 13: angka dari skrip berbeda hingga 0,003 dari naskah (0,041/0,092/0,077/0,080 vs 0,042/0,093/0,074/0,079). Angka naskah belum bisa direproduksi tepat.

## Reproduksi

1. Letakkan workbook log dan survei di `data/raw/` (folder ini tidak masuk repo).
2. Pasang paket: `pandas`, `numpy`, `scipy`, `openpyxl`.
3. Jalankan `python code/table13_pipeline.py` dari folder akar repo.

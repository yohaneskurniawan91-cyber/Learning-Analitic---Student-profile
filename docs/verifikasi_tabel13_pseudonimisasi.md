# Verifikasi Tabel 13 dan pseudonimisasi

## 1. Korelasi SRL dengan total actions (Tabel 13)

Naskah melaporkan 0,042; 0,093; 0,074; 0,079 (urutan: perencanaan, performa, refleksi, total SRL).

Yang sudah dicoba dari data kerja (160 mahasiswa yang cocok, satu baris per NIM):

- Total actions = kolom `total` pada main_v2: rho 0,075; 0,131; 0,132; 0,128.
- Kolom `ACT` (definisi lain pada data kerja): rho 0,033; 0,107; 0,083; 0,089. Paling dekat, tetapi tidak sama.
- Kolom `Tugas`: 0,092; 0,096; 0,086; 0,103.

Tidak ada kombinasi yang menghasilkan keempat angka naskah. Angka pada Tabel 13 (kolom total actions) belum dapat direproduksi.

Yang diperlukan dari pipeline asli: skrip yang menghitung total actions, daftar kolom aktivitas yang dihitung, periode (sesi 1-12 atau lainnya), dan cara menggabungkan dengan survei.

## 2. Pseudonimisasi (HMAC-SHA256)

Buku catatan kerja (notebook) tidak berisi kode HMAC, SHA256, hashlib atau pseudonim. Identifier pada data kerja adalah NIM mentah. Kecocokan dengan survei terjadi langsung pada NIM tersebut (160 kecocokan persis).

Naskah pada Bagian 3.3 menyatakan bahwa semua identifier dipseudonimkan dengan HMAC-SHA256 sebelum analisis. Pernyataan ini tidak didukung oleh pipeline yang ada di sini.

Langkah yang diperlukan:

1. Konfirmasi di pipeline asli bahwa HMAC-SHA256 dipakai pada NIM sebelum analisis, dan kunci disimpan terpisah dari data.
2. Jika tidak terkonfirmasi, ubah Bagian 3.3 agar tidak menyatakan pseudonimisasi, atau nyatakan bahwa data analisis tidak dipseudonimkan.
3. Jangan mencantumkan NIM atau kunci dalam naskah maupun lampiran.

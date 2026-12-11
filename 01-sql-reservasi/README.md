# 01. SQL: database reservasi wisata (subbab 3.10)

Skema mengikuti ERD Gambar 3.9 (wisatawan, destinasi, jadwal_layanan, reservasi, pembayaran) dengan beberapa atribut tambahan agar kueri bermakna (harga layanan, metode dan tanggal bayar). File SQL ditulis dengan SQL standar sehingga dijalankan **tanpa perubahan** di tiga DBMS.

| File | Isi |
|---|---|
| `01_skema.sql` | `CREATE TABLE` dengan PRIMARY KEY, FOREIGN KEY, UNIQUE, dan CHECK |
| `02_data_contoh.sql` | 8 wisatawan, 4 destinasi, 6 jadwal, 12 reservasi, 8 pembayaran (fiktif) |
| `03_query.sql` | Q1 JOIN empat tabel, Q2 GROUP BY per destinasi, Q3 GROUP BY + HAVING (keterisian kuota), Q4 LEFT JOIN ... IS NULL (piutang) |
| `04_uji_integritas.sql` | tiga INSERT yang sengaja salah dan harus ditolak |
| `jalankan.sh` | menjalankan semuanya di SQLite, MySQL 8.4, dan PostgreSQL 16, hasil di `hasil/` |

## Menjalankan
```bash
./jalankan.sh
```
Butuh `sqlite3` dan Docker. MySQL dan PostgreSQL dijalankan sementara dari `docker-compose.yml` (tanpa kata sandi, hanya di 127.0.0.1) lalu dimatikan lagi.

Hanya SQLite:
```bash
(echo "PRAGMA foreign_keys=ON;"; cat 01_skema.sql 02_data_contoh.sql 03_query.sql) | sqlite3 -header -column wisata.db
```
Di SQLite, pemeriksaan FOREIGN KEY harus diaktifkan dengan `PRAGMA foreign_keys=ON`.

## Hasil (diuji 11 Desember 2026)
Ketiga DBMS memberi hasil yang sama (lihat `hasil/sqlite.txt`, `hasil/mysql.txt`, `hasil/postgresql.txt`). Contoh Q2:

| destinasi | reservasi | wisatawan | pendapatan (Rp) |
|---|---:|---:|---:|
| Taman Laut Bunaken | 4 | 14 | 3.900.000 |
| Danau Toba Parapat | 2 | 16 | 2.400.000 |
| Desa Wisata Nglanggeran | 3 | 14 | 1.050.000 |
| Kawah Ijen | 2 | 10 | 400.000 |

Ketiga perintah pada `04_uji_integritas.sql` ditolak oleh ketiga DBMS (`hasil/*_integritas.txt`).

![Skema dan kueri](../images/01-skema-kueri.png)

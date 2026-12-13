# SIM Praktik Wisata

<p align="center">
  <a href="https://yeriksinggalen.github.io/karya-inovasi/sim-praktik-wisata/"><img alt="Coba Versi Online" src="https://img.shields.io/badge/Coba%20Versi%20Online-Buka%20Simulasi-2563EB?style=for-the-badge&logo=googlechrome&logoColor=white"></a>
</p>

<p align="center">
  <b>Versi online:</b> <a href="https://yeriksinggalen.github.io/karya-inovasi/sim-praktik-wisata/">https://yeriksinggalen.github.io/karya-inovasi/sim-praktik-wisata/</a><br>
  <b>Dasbor KPI dan OLAP:</b> <a href="https://yeriksinggalen.github.io/karya-inovasi/sim-praktik-wisata/dasbor/">https://yeriksinggalen.github.io/karya-inovasi/sim-praktik-wisata/dasbor/</a><br>
  <sub>Latihan alur pesanan sampai faktur di portal Karya Inovasi, dapat dibuka langsung di peramban tanpa instalasi dan tanpa login.</sub>
</p>

Kumpulan contoh praktik untuk buku **Sistem Informasi Manajemen** (Singgalen, 2026). Semua contoh bertema pariwisata, dapat dijalankan di komputer sendiri, dan memakai data fiktif atau sintetis. Repositori ini tidak berisi kredensial sungguhan.

| Folder | Subbab buku | Isi | Alat |
|---|---|---|---|
| [01-sql-reservasi](01-sql-reservasi) | 3.10 *Structured Query Language* | Skema database reservasi wisata sesuai ERD Gambar 3.9, data contoh, kueri JOIN, GROUP BY, HAVING, dan uji integritas | SQLite 3.45, MySQL 8.4, PostgreSQL 16 |
| [02-enkripsi-kata-sandi](02-enkripsi-kata-sandi) | 7.9 *Encryption* dan Perlindungan Data | Hash kata sandi dengan bcrypt dan enkripsi kolom data pribadi dengan AES-256-GCM | Python 3, bcrypt, cryptography |
| [03-dasbor-kpi-olap](03-dasbor-kpi-olap) | 5.13 Dasbor dan KPI, 5.14 OLAP | Dasbor KPI kunjungan wisata dengan *slice*, *dice*, *pivot*, *drill-down*, dan *roll-up*; buku kerja Excel | HTML dan JavaScript (tanpa server), Python pandas |
| [04-erp-pesanan-faktur](04-erp-pesanan-faktur) | 4.12 *Enterprise Resource Planning* | Alur penawaran, pesanan penjualan, faktur, dan pembayaran di Odoo 18 Community | Docker, Odoo 18, Python XML-RPC |

## Prasyarat umum
- Python 3.10 atau lebih baru (`pip install -r requirements.txt` di folder yang memerlukannya).
- Docker Desktop untuk MySQL, PostgreSQL, dan Odoo. Semua layanan hanya dibuka di `127.0.0.1`.
- Browser modern untuk membuka dasbor.

## Catatan kejujuran data
- Nama wisatawan, perusahaan, nomor identitas, dan email adalah fiktif.
- Data kunjungan pada dasbor adalah data sintetis yang dibangkitkan oleh `03-dasbor-kpi-olap/buat_data.py`, bukan statistik resmi.
- Odoo dijalankan sungguhan (bukan simulasi) dari image resmi `odoo:18` di Docker; hasil setiap langkah tercatat di `04-erp-pesanan-faktur/hasil_contoh.txt` dan tangkapan layarnya.

## Cara mengutip
Singgalen, Y. A. (2026). *SIM Praktik Wisata: Contoh SQL, enkripsi, dasbor KPI dan OLAP, serta alur ERP untuk buku Sistem Informasi Manajemen* [Kode sumber]. GitHub. https://github.com/yeriksinggalen/sim-praktik-wisata

# 04. ERP: alur pesanan sampai faktur di Odoo 18 (subbab 4.12)

Contoh ini memakai **Odoo 18 Community sungguhan** dari image Docker resmi, bukan simulasi. Perusahaan, pelanggan, dan produk adalah fiktif.

Alur: data master (pelanggan, produk layanan wisata) → penawaran → konfirmasi menjadi pesanan penjualan → faktur pelanggan → posting ke jurnal → pencatatan pembayaran.

## Menjalankan
```bash
./siapkan_odoo.sh                 # membuat basis data "wisata": lokalisasi Indonesia, rupiah, bahasa Indonesia

python alur_pesanan_faktur.py     # menjalankan seluruh alur lewat XML-RPC
```
Buka http://127.0.0.1:8069 untuk melihat hasilnya di layar. Basis data lokal yang baru dibuat memakai login bawaan Odoo `admin`/`admin`; ini hanya untuk komputer sendiri. Matikan dengan `docker compose down` (tambahkan `-v` untuk menghapus data).

## Hasil (diuji 11 Desember 2026, Odoo 18.0-20261203)
Lihat `hasil_contoh.txt`. Ringkasnya:

| Langkah | Dokumen | Status |
|---|---|---|
| Penawaran | S00001 | draft, Rp8.300.000 + PPN Rp913.000 = Rp9.213.000 |
| Pesanan penjualan | S00001 | sale (Order Penjualan), siap difakturkan |
| Faktur | INV/2026/00001 | posted (Terekam) |
| Pembayaran | INV/2026/00001 | paid (Lunas), sisa Rp0 |

Jurnal otomatis: piutang usaha debit Rp9.213.000; penjualan kredit Rp8.300.000; PPN keluaran kredit Rp913.000. Pajak bawaan lokalisasi Indonesia Odoo adalah PPN 12% atas DPP nilai lain 11/12, sehingga tarif efektifnya 11%.

![Alur Odoo](../images/04-alur-odoo.png)
![Pesanan penjualan](tangkapan-layar/02-pesanan-penjualan.png)
![Faktur lunas](tangkapan-layar/03-faktur.png)

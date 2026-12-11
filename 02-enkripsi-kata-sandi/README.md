# 02. Hash kata sandi dan enkripsi data (subbab 7.9)

`contoh_keamanan.py` memperlihatkan dua teknik yang sering tertukar:

1. **Hash kata sandi dengan bcrypt.** Kata sandi tidak disimpan, hanya hash-nya. Salt acak membuat hash berbeda walaupun kata sandinya sama, dan faktor biaya membuat penebakan sangat lambat. Perbandingan kecepatan dengan SHA-256 biasa ikut diukur.
2. **Enkripsi kolom data pribadi dengan AES-256-GCM.** Nomor identitas wisatawan (fiktif) dienkripsi sebelum disimpan dan dapat dibuka kembali oleh aplikasi yang memegang kunci. Mode GCM juga mendeteksi data yang diubah, dipindah ke baris lain, atau dibuka dengan kunci yang salah.

```bash
pip install -r requirements.txt
python contoh_keamanan.py
```
Contoh keluaran ada di `hasil_contoh.txt` (nilai hash, ciphertext, dan waktu akan berbeda setiap kali dijalankan).

Kunci AES dibuat acak saat program berjalan dan tidak disimpan. Pada sistem nyata, kunci disimpan di *key management service* atau variabel lingkungan, dipisahkan dari database, dan dirotasi berkala.

![Hash dan enkripsi](../images/02-hash-enkripsi.png)

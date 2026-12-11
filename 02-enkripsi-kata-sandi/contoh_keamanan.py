"""Contoh Penerapan 7.9: hash kata sandi (bcrypt) dan enkripsi data wisatawan (AES-256-GCM).

Jalankan:  pip install -r requirements.txt  lalu  python contoh_keamanan.py
Semua kata sandi dan data di sini fiktif. Kunci AES dibuat acak setiap kali program berjalan
dan tidak disimpan di repositori; pada sistem nyata kunci diambil dari key management service
atau variabel lingkungan, tidak pernah ditulis di kode sumber.
"""
import base64, hashlib, os, time
import bcrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

def garis(judul):
    print('\n' + '=' * 70 + f'\n{judul}\n' + '=' * 70)

# ---------------------------------------------------------------- 1. Hash kata sandi
garis('1. Pendaftaran akun: kata sandi disimpan sebagai hash bcrypt')
kata_sandi = 'Pantai#Bunaken2026'           # contoh, bukan kata sandi sungguhan
t0 = time.perf_counter()
hash1 = bcrypt.hashpw(kata_sandi.encode(), bcrypt.gensalt(rounds=12))
lama = time.perf_counter() - t0
hash2 = bcrypt.hashpw(kata_sandi.encode(), bcrypt.gensalt(rounds=12))
print('Kata sandi asli        :', kata_sandi)
print('Hash tersimpan (1)     :', hash1.decode())
print('Hash kata sandi sama(2):', hash2.decode())
print('Kedua hash berbeda?    :', hash1 != hash2, '(karena salt acak berbeda)')
print('Bagian hash            : $2b$ = algoritma, 12 = faktor biaya, 22 karakter berikutnya = salt')
print(f'Waktu membuat 1 hash   : {lama*1000:.0f} ms')

garis('2. Login: kata sandi yang diketik dicocokkan dengan hash')
for coba in ['Pantai#Bunaken2026', 'pantai#bunaken2026', 'Pantai#Bunaken2025']:
    print(f'{coba:<22} ->', 'BERHASIL' if bcrypt.checkpw(coba.encode(), hash1) else 'DITOLAK')

garis('3. Mengapa bukan SHA-256 biasa? Bandingkan kecepatan menebak')
n = 200_000
t0 = time.perf_counter()
for i in range(n):
    hashlib.sha256(f'tebakan{i}'.encode()).digest()
sha = n / (time.perf_counter() - t0)
t0 = time.perf_counter()
for i in range(5):
    bcrypt.hashpw(f'tebakan{i}'.encode(), bcrypt.gensalt(rounds=12))
bc = 5 / (time.perf_counter() - t0)
print(f'SHA-256 : {sha:,.0f} tebakan per detik')
print(f'bcrypt  : {bc:,.1f} tebakan per detik (faktor biaya 12)')
print(f'bcrypt kira-kira {sha/bc:,.0f} kali lebih lambat ditebak pada komputer yang sama')
print('SHA-256 tanpa salt juga selalu memberi hasil sama:',
      hashlib.sha256(b'Pantai#Bunaken2026').hexdigest()[:32] + '...')

# ---------------------------------------------------------------- 2. Enkripsi data
garis('4. Enkripsi kolom sensitif (nomor identitas wisatawan) dengan AES-256-GCM')
kunci = AESGCM.generate_key(bit_length=256)      # dibuat acak, tidak disimpan
aes = AESGCM(kunci)
nik = '7171010101900001'                         # nomor fiktif
nonce = os.urandom(12)                           # wajib unik untuk setiap enkripsi
konteks = b'wisatawan:1'                         # associated data: mengikat sandi ke baris data
sandi = aes.encrypt(nonce, nik.encode(), konteks)
disimpan = base64.b64encode(nonce + sandi).decode()
print('Teks asli (plaintext)  :', nik)
print('Disimpan di database   :', disimpan)
print('Panjang kunci          :', len(kunci) * 8, 'bit')

garis('5. Dekripsi oleh aplikasi yang memegang kunci')
mentah = base64.b64decode(disimpan)
print('Hasil dekripsi         :', aes.decrypt(mentah[:12], mentah[12:], konteks).decode())

garis('6. Data diubah tanpa izin atau kunci salah: dekripsi ditolak')
rusak = bytearray(mentah); rusak[15] ^= 0x01
for label, fn in [('Satu bit diubah', lambda: aes.decrypt(bytes(rusak[:12]), bytes(rusak[12:]), konteks)),
                  ('Dipindah ke baris lain', lambda: aes.decrypt(mentah[:12], mentah[12:], b'wisatawan:2')),
                  ('Kunci lain', lambda: AESGCM(AESGCM.generate_key(bit_length=256)).decrypt(mentah[:12], mentah[12:], konteks))]:
    try:
        fn(); print(f'{label:<24}: terbaca (TIDAK diharapkan)')
    except InvalidTag:
        print(f'{label:<24}: DITOLAK (InvalidTag)')

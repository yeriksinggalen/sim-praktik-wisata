-- Setiap perintah di bawah ini SENGAJA salah dan harus DITOLAK oleh DBMS.
-- (a) foreign key: jadwal 99 tidak ada
INSERT INTO reservasi VALUES (90,1,99,2,'menunggu');
-- (b) UNIQUE: reservasi 1 sudah punya pembayaran (relasi 1 ke 0..1)
INSERT INTO pembayaran VALUES (90,1,100000,'transfer','2026-06-30');
-- (c) CHECK: status di luar daftar yang diizinkan
INSERT INTO reservasi VALUES (91,1,1,2,'selesai');

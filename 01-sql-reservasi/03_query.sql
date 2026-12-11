-- Q1. JOIN: daftar reservasi lengkap dengan nama wisatawan, destinasi, layanan, dan status pembayaran
SELECT r.id_reservasi, w.nama AS wisatawan, d.nama AS destinasi, j.nama_layanan,
       r.jumlah, r.status,
       CASE WHEN p.id_pembayaran IS NULL THEN 'belum bayar' ELSE p.metode END AS pembayaran
FROM reservasi r
JOIN wisatawan w      ON w.id_wisatawan = r.id_wisatawan
JOIN jadwal_layanan j ON j.id_jadwal    = r.id_jadwal
JOIN destinasi d      ON d.id_destinasi = j.id_destinasi
LEFT JOIN pembayaran p ON p.id_reservasi = r.id_reservasi
ORDER BY r.id_reservasi;

-- Q2. GROUP BY: rekap per destinasi (reservasi tidak batal), urut dari pendapatan terbesar
SELECT d.nama AS destinasi,
       COUNT(r.id_reservasi)          AS jml_reservasi,
       SUM(r.jumlah)                  AS jml_wisatawan,
       COALESCE(SUM(p.jumlah_bayar),0) AS pendapatan
FROM destinasi d
JOIN jadwal_layanan j ON j.id_destinasi = d.id_destinasi
JOIN reservasi r      ON r.id_jadwal    = j.id_jadwal AND r.status <> 'batal'
LEFT JOIN pembayaran p ON p.id_reservasi = r.id_reservasi
GROUP BY d.nama
ORDER BY pendapatan DESC;

-- Q3. GROUP BY + HAVING: tingkat keterisian jadwal minimal 40 persen
SELECT j.nama_layanan, j.kuota,
       SUM(r.jumlah) AS terisi,
       ROUND(SUM(r.jumlah) * 100.0 / j.kuota, 1) AS persen_terisi
FROM jadwal_layanan j
JOIN reservasi r ON r.id_jadwal = j.id_jadwal AND r.status <> 'batal'
GROUP BY j.id_jadwal, j.nama_layanan, j.kuota
HAVING SUM(r.jumlah) * 100.0 / j.kuota >= 40
ORDER BY persen_terisi DESC;

-- Q4. LEFT JOIN ... IS NULL: reservasi aktif yang belum memiliki pembayaran (piutang)
SELECT r.id_reservasi, w.nama AS wisatawan, j.nama_layanan,
       r.jumlah * j.harga AS tagihan
FROM reservasi r
JOIN wisatawan w      ON w.id_wisatawan = r.id_wisatawan
JOIN jadwal_layanan j ON j.id_jadwal    = r.id_jadwal
LEFT JOIN pembayaran p ON p.id_reservasi = r.id_reservasi
WHERE p.id_pembayaran IS NULL AND r.status = 'menunggu'
ORDER BY tagihan DESC;

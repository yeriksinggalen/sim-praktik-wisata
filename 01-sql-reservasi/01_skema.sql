-- Skema database reservasi wisata (mengikuti ERD Gambar 3.9 BUKU SIM)
-- Ditulis dengan SQL standar agar berjalan sama di SQLite, MySQL 8, dan PostgreSQL 16.
DROP TABLE IF EXISTS pembayaran;
DROP TABLE IF EXISTS reservasi;
DROP TABLE IF EXISTS jadwal_layanan;
DROP TABLE IF EXISTS destinasi;
DROP TABLE IF EXISTS wisatawan;

CREATE TABLE wisatawan (
  id_wisatawan  INTEGER      PRIMARY KEY,
  nama          VARCHAR(80)  NOT NULL,
  email         VARCHAR(120) NOT NULL UNIQUE,
  asal_kota     VARCHAR(60)
);

CREATE TABLE destinasi (
  id_destinasi  INTEGER      PRIMARY KEY,
  nama          VARCHAR(80)  NOT NULL,
  kabupaten     VARCHAR(60)  NOT NULL,
  kapasitas     INTEGER      NOT NULL CHECK (kapasitas > 0)
);

CREATE TABLE jadwal_layanan (
  id_jadwal     INTEGER      PRIMARY KEY,
  id_destinasi  INTEGER      NOT NULL,
  nama_layanan  VARCHAR(80)  NOT NULL,
  waktu_mulai   TIMESTAMP    NOT NULL,
  kuota         INTEGER      NOT NULL CHECK (kuota > 0),
  harga         DECIMAL(12,2) NOT NULL CHECK (harga >= 0),
  FOREIGN KEY (id_destinasi) REFERENCES destinasi (id_destinasi)
);

CREATE TABLE reservasi (
  id_reservasi  INTEGER      PRIMARY KEY,
  id_wisatawan  INTEGER      NOT NULL,
  id_jadwal     INTEGER      NOT NULL,
  jumlah        INTEGER      NOT NULL CHECK (jumlah > 0),
  status        VARCHAR(12)  NOT NULL CHECK (status IN ('menunggu','lunas','batal')),
  FOREIGN KEY (id_wisatawan) REFERENCES wisatawan (id_wisatawan),
  FOREIGN KEY (id_jadwal)    REFERENCES jadwal_layanan (id_jadwal)
);

CREATE TABLE pembayaran (
  id_pembayaran INTEGER      PRIMARY KEY,
  id_reservasi  INTEGER      NOT NULL UNIQUE,   -- UNIQUE: satu reservasi paling banyak satu pembayaran (1 ke 0..1)
  jumlah_bayar  DECIMAL(12,2) NOT NULL CHECK (jumlah_bayar > 0),
  metode        VARCHAR(20)  NOT NULL,
  tanggal_bayar DATE         NOT NULL,
  FOREIGN KEY (id_reservasi) REFERENCES reservasi (id_reservasi)
);

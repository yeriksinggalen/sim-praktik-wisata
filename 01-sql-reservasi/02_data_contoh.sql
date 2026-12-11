-- Data contoh fiktif (nama dan email bukan orang sungguhan)
INSERT INTO wisatawan VALUES
 (1,'Ayu Lestari','ayu@contoh.id','Manado'),
 (2,'Budi Santoso','budi@contoh.id','Jakarta'),
 (3,'Citra Dewi','citra@contoh.id','Surabaya'),
 (4,'Dimas Pratama','dimas@contoh.id','Makassar'),
 (5,'Eka Putri','eka@contoh.id','Salatiga'),
 (6,'Fajar Nugroho','fajar@contoh.id','Yogyakarta'),
 (7,'Gita Maharani','gita@contoh.id','Denpasar'),
 (8,'Hendra Wijaya','hendra@contoh.id','Medan');

INSERT INTO destinasi VALUES
 (1,'Taman Laut Bunaken','Kota Manado',300),
 (2,'Desa Wisata Nglanggeran','Gunungkidul',200),
 (3,'Danau Toba Parapat','Simalungun',400),
 (4,'Kawah Ijen','Banyuwangi',250);

INSERT INTO jadwal_layanan VALUES
 (1,1,'Snorkeling pagi',        '2026-07-04 08:00:00',20,350000),
 (2,1,'Diving bersertifikat',   '2026-07-04 13:00:00',10,900000),
 (3,2,'Trekking Gunung Api Purba','2026-07-05 05:00:00',25,75000),
 (4,2,'Kelas membatik',         '2026-07-05 10:00:00',15,120000),
 (5,3,'Tur kapal Pulau Samosir','2026-07-06 09:00:00',40,150000),
 (6,4,'Pendakian blue fire',    '2026-07-06 01:00:00',30,200000);

INSERT INTO reservasi VALUES
 (1,1,1,4,'lunas'),
 (2,2,1,2,'lunas'),
 (3,3,2,2,'lunas'),
 (4,4,3,6,'lunas'),
 (5,5,3,3,'menunggu'),
 (6,6,4,5,'lunas'),
 (7,7,5,10,'lunas'),
 (8,8,5,4,'batal'),
 (9,1,6,2,'lunas'),
 (10,2,6,8,'menunggu'),
 (11,3,5,6,'lunas'),
 (12,4,1,6,'menunggu');

INSERT INTO pembayaran VALUES
 (1,1,1400000,'transfer','2026-06-20'),
 (2,2,700000,'e-wallet','2026-06-21'),
 (3,3,1800000,'kartu kredit','2026-06-22'),
 (4,4,450000,'e-wallet','2026-06-22'),
 (5,6,600000,'transfer','2026-06-25'),
 (6,7,1500000,'transfer','2026-06-26'),
 (7,9,400000,'e-wallet','2026-06-28'),
 (8,11,900000,'e-wallet','2026-06-29');

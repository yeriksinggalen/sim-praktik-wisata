#!/usr/bin/env bash
# Menjalankan skema, data, kueri, dan uji integritas yang sama di SQLite, MySQL 8.4, dan PostgreSQL 16.
# Butuh: sqlite3 dan Docker (untuk MySQL dan PostgreSQL). Hasil disimpan di folder hasil/.
set -u
cd "$(dirname "$0")"; mkdir -p hasil
FK_SQL=$(sed -n '/^INSERT/p' 04_uji_integritas.sql)

echo "== SQLite $(sqlite3 --version | cut -d' ' -f1)"
rm -f hasil/wisata.db
(echo "PRAGMA foreign_keys=ON;"; cat 01_skema.sql 02_data_contoh.sql) | sqlite3 hasil/wisata.db
sqlite3 -header -column hasil/wisata.db < 03_query.sql > hasil/sqlite.txt
while IFS= read -r s; do echo "PRAGMA foreign_keys=ON; $s" | sqlite3 hasil/wisata.db 2>&1; done <<< "$FK_SQL" > hasil/sqlite_integritas.txt
rm -f hasil/wisata.db

docker compose up -d >/dev/null
for i in $(seq 1 60); do
  docker compose exec -T mysql mysqladmin ping -uroot --silent >/dev/null 2>&1 && \
  docker compose exec -T postgres pg_isready -U postgres >/dev/null 2>&1 && break; sleep 2; done
sleep 3

echo "== MySQL $(docker compose exec -T mysql mysql -V | awk '{print $3}')"
cat 01_skema.sql 02_data_contoh.sql | docker compose exec -T mysql mysql -uroot wisata
docker compose exec -T mysql mysql -uroot --table wisata < 03_query.sql > hasil/mysql.txt
while IFS= read -r s; do echo "$s" | docker compose exec -T mysql mysql -uroot wisata 2>&1; done <<< "$FK_SQL" > hasil/mysql_integritas.txt

echo "== PostgreSQL $(docker compose exec -T postgres postgres -V | awk '{print $3}')"
cat 01_skema.sql 02_data_contoh.sql | docker compose exec -T postgres psql -q -U postgres -d wisata -v ON_ERROR_STOP=1
docker compose exec -T postgres psql -U postgres -d wisata < 03_query.sql > hasil/postgresql.txt
while IFS= read -r s; do echo "$s" | docker compose exec -T postgres psql -U postgres -d wisata 2>&1; done <<< "$FK_SQL" > hasil/postgresql_integritas.txt

docker compose down >/dev/null 2>&1
echo "Selesai. Lihat folder hasil/"

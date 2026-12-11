#!/usr/bin/env bash
# Membuat basis data Odoo "wisata" dari nol: perusahaan berlokasi di Indonesia, bagan akun Indonesia (l10n_id),
# mata uang rupiah, bahasa Indonesia, modul Penjualan dan Faktur. Tanpa data demo.
set -euo pipefail
cd "$(dirname "$0")"
docker compose up -d db
until docker compose exec -T db pg_isready -U odoo >/dev/null 2>&1; do sleep 1; done
docker compose stop odoo >/dev/null 2>&1 || true
docker compose exec -T db dropdb -U odoo --if-exists wisata
echo "1/3 membuat basis data dan memuat bahasa Indonesia..."
docker compose run --rm odoo odoo -d wisata -i base --without-demo=all --load-language=id_ID --stop-after-init --log-level=warn
echo "2/3 menetapkan negara perusahaan Indonesia, bahasa id_ID, zona waktu WITA..."
docker compose exec -T db psql -q -v ON_ERROR_STOP=1 -U odoo -d wisata -c \
  "UPDATE res_partner SET country_id=(SELECT id FROM res_country WHERE code='ID'), lang='id_ID', tz='Asia/Makassar' WHERE id IN (SELECT partner_id FROM res_company UNION SELECT partner_id FROM res_users WHERE login='admin');"
echo "3/3 memasang modul Penjualan, Faktur, dan lokalisasi Indonesia..."
docker compose run --rm odoo odoo -d wisata -i sale_management,account,l10n_id --without-demo=all --stop-after-init --log-level=warn
docker compose up -d odoo
until curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8069/web/login | grep -q 200; do sleep 2; done
echo "Odoo siap di http://127.0.0.1:8069 (basis data: wisata)"

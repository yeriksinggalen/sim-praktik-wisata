"""Contoh Penerapan 4.12: alur pesanan penjualan sampai faktur dan pembayaran di Odoo 18 Community.

Skrip ini memakai XML-RPC (API eksternal Odoo) untuk menjalankan langkah yang sama dengan yang
dilakukan pengguna di layar: data master -> penawaran -> pesanan penjualan -> faktur -> pembayaran.
Jalankan setelah `docker compose up -d` dan basis data `wisata` dibuat (lihat README).
Login admin/admin adalah bawaan basis data lokal baru; ganti lewat variabel lingkungan bila diubah.
"""
import os, xmlrpc.client
URL = os.getenv('ODOO_URL', 'http://127.0.0.1:8069')
DB = os.getenv('ODOO_DB', 'wisata')
USER = os.getenv('ODOO_USER', 'admin')
PWD = os.getenv('ODOO_PASSWORD', 'admin')

common = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/common')
uid = common.authenticate(DB, USER, PWD, {})
m = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/object', allow_none=True)
def x(model, method, *args, **kw):
    return m.execute_kw(DB, uid, PWD, model, method, list(args), kw)
def one(model, dom, fields=None):
    r = x(model, 'search_read', dom, fields=fields or ['id'], limit=1)
    return r[0] if r else None

print('Versi Odoo:', common.version()['server_version'])

# 0. Profil perusahaan (fiktif) dan mata uang rupiah
co = x('res.users', 'read', [uid], fields=['company_id'])[0]['company_id'][0]
idr = one('res.currency', [('name', '=', 'IDR'), ('active', 'in', [True, False])])
x('res.currency', 'write', [idr['id']], {'active': True})
x('res.company', 'write', [co], {'name': 'PT Wisata Nusantara Lestari (fiktif)', 'city': 'Manado',
                                 'country_id': one('res.country', [('code', '=', 'ID')])['id']})
print('Mata uang perusahaan:', x('res.company', 'read', [co], fields=['currency_id'])[0]['currency_id'][1])

# 1. Data master: pelanggan (biro perjalanan) dan produk layanan wisata
def ensure(model, dom, vals):
    r = one(model, dom)
    return r['id'] if r else x(model, 'create', vals)
cust = ensure('res.partner', [('name', '=', 'CV Jelajah Sulawesi (fiktif)')],
              {'name': 'CV Jelajah Sulawesi (fiktif)', 'is_company': True, 'city': 'Makassar',
               'email': 'reservasi@jelajah.contoh.id'})
PROD = [('Paket Snorkeling Bunaken 1 Hari', 'WIS-SNK', 350000),
        ('Paket Diving Bersertifikat', 'WIS-DIV', 900000),
        ('Transfer Bandara Sam Ratulangi', 'WIS-TRF', 250000)]
pid = {}
for nama, kode, harga in PROD:
    pid[kode] = ensure('product.product', [('default_code', '=', kode)],
                       {'name': nama, 'default_code': kode, 'type': 'service', 'list_price': harga,
                        'invoice_policy': 'order', 'sale_ok': True})
print('Pelanggan id', cust, '| produk', pid)

# 2. Penawaran (quotation) berisi tiga baris layanan
so = x('sale.order', 'create', {'partner_id': cust, 'client_order_ref': 'Rombongan Juli 2026',
       'order_line': [(0, 0, {'product_id': pid['WIS-SNK'], 'product_uom_qty': 12}),
                      (0, 0, {'product_id': pid['WIS-DIV'], 'product_uom_qty': 4}),
                      (0, 0, {'product_id': pid['WIS-TRF'], 'product_uom_qty': 2})]})
r = x('sale.order', 'read', [so], fields=['name', 'state', 'amount_untaxed', 'amount_tax', 'amount_total'])[0]
print(f"Penawaran  {r['name']}: status={r['state']}, sebelum pajak={r['amount_untaxed']:,.0f}, pajak={r['amount_tax']:,.0f}, total={r['amount_total']:,.0f}")

# 3. Konfirmasi -> pesanan penjualan
x('sale.order', 'action_confirm', [so])
r = x('sale.order', 'read', [so], fields=['name', 'state', 'invoice_status'])[0]
print(f"Pesanan    {r['name']}: status={r['state']}, status faktur={r['invoice_status']}")

# 4. Buat faktur dari pesanan, lalu posting (validasi) ke jurnal
sctx = {'active_model': 'sale.order', 'active_ids': [so], 'active_id': so}
w = x('sale.advance.payment.inv', 'create', {'advance_payment_method': 'delivered'}, context=sctx)
try:
    x('sale.advance.payment.inv', 'create_invoices', [w], context=sctx)
except xmlrpc.client.Fault as e:          # tombol mengembalikan aksi layar berisi nilai None;
    if 'cannot marshal None' not in e.faultString:   # fakturnya tetap sudah dibuat
        raise
inv = x('sale.order', 'read', [so], fields=['invoice_ids'])[0]['invoice_ids'][0]
x('account.move', 'action_post', [inv])
f = x('account.move', 'read', [inv], fields=['name', 'state', 'payment_state', 'amount_total', 'invoice_origin'])[0]
print(f"Faktur     {f['name']}: status={f['state']}, pembayaran={f['payment_state']}, total={f['amount_total']:,.0f}, asal={f['invoice_origin']}")

# 5. Catat pembayaran penuh lewat wizard Register Payment
ctx = {'active_model': 'account.move', 'active_ids': [inv]}
wiz = x('account.payment.register', 'create', {}, context=ctx)
try:
    x('account.payment.register', 'action_create_payments', [wiz], context=ctx)
except xmlrpc.client.Fault as e:
    if 'cannot marshal None' not in e.faultString:
        raise
f = x('account.move', 'read', [inv], fields=['name', 'payment_state', 'amount_residual'])[0]
print(f"Pembayaran {f['name']}: status pembayaran={f['payment_state']}, sisa tagihan={f['amount_residual']:,.0f}")

# 6. Jejak jurnal yang terbentuk otomatis
for ln in x('account.move.line', 'search_read', [('move_id', '=', inv)], fields=['account_id', 'debit', 'credit']):
    print(f"   Jurnal faktur: {ln['account_id'][1]:<45} debit {ln['debit']:>12,.0f} kredit {ln['credit']:>12,.0f}")
print('ID untuk tangkapan layar:', {'sale_order': so, 'invoice': inv, 'partner': cust})

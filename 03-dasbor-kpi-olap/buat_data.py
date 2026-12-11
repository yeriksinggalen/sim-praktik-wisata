"""Membuat dataset SINTETIS kunjungan wisata (bukan data resmi) untuk contoh dasbor KPI dan OLAP.
Hasil: data/kunjungan_wisata.csv (tabel fakta) dan data/kunjungan_wisata.xlsx (fakta + pivot)."""
import csv, json, math, random
random.seed(2026)
DEST = [('Taman Laut Bunaken','Sulawesi Utara',5200,0.34,420000),
        ('Desa Wisata Nglanggeran','DI Yogyakarta',6100,0.06,95000),
        ('Danau Toba Parapat','Sumatera Utara',7400,0.12,180000),
        ('Kawah Ijen','Jawa Timur',4300,0.28,210000)]
SAL = [('Langsung',0.45),('Agen perjalanan daring',0.35),('Biro perjalanan',0.20)]
MUSIM = [0.85,0.80,0.90,0.95,1.00,1.20,1.35,1.25,0.95,0.90,0.95,1.30]   # Jan..Des
rows = []
for th, tumbuh in [(2024,1.00),(2025,1.11)]:
    for b in range(1,13):
        for nama, prov, basis, porsi_man, harga in DEST:
            for asal, porsi in [('Domestik',1-porsi_man),('Mancanegara',porsi_man)]:
                for sal, ps in SAL:
                    ps2 = ps + (0.10 if asal=='Mancanegara' and sal=='Agen perjalanan daring' else 0) - (0.05 if asal=='Mancanegara' and sal=='Langsung' else 0)
                    k = basis*tumbuh*MUSIM[b-1]*porsi*ps2*random.uniform(0.9,1.1)
                    k = int(round(k))
                    hp = harga*(1.9 if asal=='Mancanegara' else 1.0)*random.uniform(0.95,1.05)
                    rows.append(dict(tahun=th, kuartal=f'K{(b-1)//3+1}', bulan=b, destinasi=nama, provinsi=prov,
                                     asal_wisatawan=asal, saluran=sal, kunjungan=k,
                                     pendapatan=int(round(k*hp, -3)),
                                     skor_kepuasan=round(min(5, random.gauss(4.3 if nama!='Danau Toba Parapat' else 4.0, 0.12)),2)))
with open('data/kunjungan_wisata.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
json.dump(dict(rows=rows, target={'2024':300000,'2025':330000}), open('data/kunjungan_wisata.json','w'))
print(len(rows), 'baris;', 'total kunjungan per tahun:',
      {t: sum(r['kunjungan'] for r in rows if r['tahun']==t) for t in (2024,2025)})

# Buku kerja Excel: lembar Fakta + hasil pivot (roll-up, slice, dice) dibuat dengan pandas
import pandas as pd
df = pd.DataFrame(rows)
with pd.ExcelWriter('data/kunjungan_wisata.xlsx') as xw:
    df.to_excel(xw, sheet_name='Fakta', index=False)
    pd.pivot_table(df, values='kunjungan', index='destinasi', columns='tahun', aggfunc='sum', margins=True, margins_name='Total').to_excel(xw, sheet_name='Pivot destinasi x tahun')
    pd.pivot_table(df[df.tahun==2025], values='kunjungan', index='kuartal', columns='asal_wisatawan', aggfunc='sum', margins=True, margins_name='Total').to_excel(xw, sheet_name='Slice 2025 kuartal x asal')
    d = df[(df.tahun==2025)&(df.asal_wisatawan=='Mancanegara')&(df.destinasi.isin(['Taman Laut Bunaken','Kawah Ijen']))]
    pd.pivot_table(d, values=['kunjungan','pendapatan'], index=['destinasi','saluran'], aggfunc='sum').to_excel(xw, sheet_name='Dice mancanegara')

# Data untuk dasbor HTML (dibaca index.html tanpa server)
open('data/data.js','w').write('const DATA = ' + json.dumps(dict(rows=rows, target={'2024':300000,'2025':330000})) + ';\n')

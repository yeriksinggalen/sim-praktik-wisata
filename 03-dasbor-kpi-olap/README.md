# 03. Dasbor KPI dan OLAP kunjungan wisata (subbab 5.13 dan 5.14)

Buka `index.html` langsung di browser (tidak perlu server atau internet).

- **KPI**: total kunjungan, pertumbuhan tahunan, capaian target, pendapatan, pendapatan per kunjungan, porsi wisatawan mancanegara, dan skor kepuasan.
- **Slice**: memilih satu tahun atau beberapa kuartal.
- **Dice**: memilih sebagian destinasi, asal wisatawan, dan saluran pemesanan sekaligus.
- **Pivot**: memilih dimensi baris dan kolom, atau menukarnya.
- **Drill-down / roll-up**: berpindah tingkat waktu tahun, kuartal, dan bulan.

Data: `data/kunjungan_wisata.csv` (576 baris fakta: 2 tahun × 12 bulan × 4 destinasi × 2 asal × 3 saluran) adalah **data sintetis** dari `buat_data.py` (seed 2026), bukan data resmi. `data/kunjungan_wisata.xlsx` berisi lembar Fakta dan tiga hasil pivot (destinasi × tahun, *slice* 2025, *dice* mancanegara); pembaca dapat membuat PivotTable Excel sendiri dari lembar Fakta.

```bash
pip install pandas openpyxl
python buat_data.py   # membuat ulang CSV, XLSX, dan data/data.js
```

![Ringkasan KPI](tangkapan-layar/01-ringkasan-kpi.png)
![Slice, dice, dan drill-down](tangkapan-layar/02-slice-dice-drilldown.png)

# Proyek Big Data & Analitik — Prediksi Keterlambatan Pengiriman Supply Chain
**Kelas 7A Prodi Teknologi Informasi — FST UIN Salatiga**

## 1. Sumber Dataset
- **Dataset:** DataCo Smart Supply Chain for Big Data Analysis (180.519 transaksi, 53 atribut)
- **Tautan Kaggle:** https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis

## 2. Struktur Folder
```text
proyek-bigdata-7a/
├── data/
│   ├── raw/                  # Tempat menyimpan dataset mentah DataCoSupplyChainDataset.csv
│   └── processed/            # hasil_prediksi_preskriptif.csv (data matang untuk web dashboard)
├── notebooks/
│   └── 1_pipeline_pyspark.ipynb  # Pipeline Cleaning, EDA, Spark ML, & Logika Preskriptif
├── app.py                    # Kode utama Web Dashboard Dinamis (Streamlit + Plotly)
├── requirements.txt          # Daftar pustaka Python untuk Web Dashboard
└── README.md                 # Panduan instalasi dan menjalankan aplikasi
```

## 3. Cara Menjalankan Web Dashboard di Localhost
1. Buka terminal/CMD di dalam folder `proyek-bigdata-7a/`.
2. Instal pustaka yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi Streamlit secara lokal:
   ```bash
   streamlit run app.py
   ```
4. Akses dashboard melalui browser pada alamat `http://localhost:8501`.

## 4. Cara Menjalankan Ulang Pipeline PySpark (Opsional)
Data hasil olahan (`data/processed/hasil_prediksi_preskriptif.csv`) sudah tersedia siap pakai. Jika ingin menjalankan ulang proses PySpark dari awal:
1. Salin file `DataCoSupplyChainDataset.csv` ke dalam folder `data/raw/`.
2. Pastikan `pyspark` terinstal (`pip install pyspark`), lalu jalankan seluruh sel di `notebooks/1_pipeline_pyspark.ipynb`.

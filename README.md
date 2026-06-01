# Pendeteksi Penyakit Scab pada Umbi Kentang

Aplikasi prototype berbasis **Streamlit** dan **OpenCV** untuk mendeteksi indikasi penyakit **common scab** pada umbi kentang menggunakan segmentasi warna HSV dan analisis kontur.

## Fitur

- Upload gambar umbi kentang dalam format JPG, JPEG, atau PNG.
- Deteksi area coklat mencurigakan menggunakan HSV color segmentation.
- Penandaan area terdeteksi dengan kontur merah.
- Ringkasan hasil berupa status deteksi, confidence, persentase area terdampak, jumlah lesi, dan tingkat keparahan.
- Parameter deteksi dapat diatur melalui sidebar.
- Dilengkapi contoh gambar uji pada folder `examples/`.

## Struktur File

```text
potato_scab_detector/
├── app.py
├── requirements.txt
├── README.md
└── examples/
    ├── README_CONTOH.md
    ├── contoh_kentang_sehat.png
    └── contoh_kentang_scab.png
```

## Instalasi

Direkomendasikan menggunakan Python 3.10 atau lebih baru.

### 1. Buat virtual environment

```bash
python -m venv venv
```

### 2. Aktifkan virtual environment

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependency

```bash
pip install -r requirements.txt
```

## Menjalankan Aplikasi

```bash
streamlit run app.py
```

Setelah dijalankan, aplikasi akan terbuka di browser melalui alamat lokal seperti:

```text
http://localhost:8501
```

## Cara Penggunaan

1. Buka aplikasi Streamlit.
2. Upload foto close-up umbi kentang.
3. Atur parameter deteksi jika diperlukan:
   - Minimal luas lesi
   - Ambang area terdampak
   - Sensitivitas warna
4. Klik tombol **Analisis Sekarang**.
5. Lihat hasil deteksi dan ringkasan analisis.

## Contoh Pengujian

Paket ini sudah menyediakan gambar contoh di folder `examples/`.

### Contoh 1 — Kentang Sehat

Gunakan file:

```text
examples/contoh_kentang_sehat.png
```

Ekspektasi hasil:

- Status cenderung **SEHAT**.
- Area terdampak rendah.
- Jumlah lesi sedikit atau nol.

### Contoh 2 — Kentang dengan Scab Simulasi

Gunakan file:

```text
examples/contoh_kentang_scab.png
```

Ekspektasi hasil:

- Status cenderung **TERDETEKSI SCAB**.
- Area coklat gelap akan diberi kontur merah.
- Jumlah lesi lebih tinggi dibanding contoh sehat.

> Catatan: contoh gambar bersifat sintetis/ilustratif untuk demonstrasi aplikasi, bukan dataset resmi.

## Tips Pengaturan Parameter

Jika hasil terlalu sensitif dan banyak area sehat ikut terdeteksi:

- Naikkan `Minimal luas lesi`.
- Naikkan `Ambang area terdampak (%)`.
- Turunkan `Sensitivitas warna`.

Jika area scab tidak terdeteksi:

- Turunkan `Minimal luas lesi`.
- Turunkan `Ambang area terdampak (%)`.
- Naikkan `Sensitivitas warna`.

## Catatan Penting

Aplikasi ini merupakan **prototype berbasis aturan**, bukan model AI/deep learning. Hasil deteksi dapat menghasilkan false positive, terutama jika foto memiliki:

- Bayangan kuat
- Memar pada umbi
- Tanah yang masih menempel
- Pencahayaan tidak stabil
- Penyakit lain dengan warna/gejala mirip

Untuk akurasi produksi, aplikasi dapat dikembangkan menggunakan model CNN seperti MobileNet, EfficientNet, atau YOLO segmentation dengan dataset penyakit umbi kentang.

## Rekomendasi Foto

Agar hasil lebih baik:

- Gunakan foto close-up.
- Pastikan pencahayaan cukup dan merata.
- Hindari bayangan tajam.
- Gunakan latar belakang polos.
- Bersihkan tanah berlebih pada permukaan umbi.

## Lisensi

Prototype ini bebas digunakan dan dikembangkan untuk kebutuhan pembelajaran, riset, atau pengembangan awal sistem deteksi penyakit tanaman.

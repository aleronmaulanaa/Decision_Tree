# 🌳 Decision Tree Classification – Cancer Dataset (Streamlit App)

Aplikasi ini merupakan aplikasi web interaktif berbasis **Streamlit** yang digunakan untuk melakukan **klasifikasi menggunakan algoritma Decision Tree** pada dataset kesehatan (cancer/stroke dataset).  
Aplikasi ini menampilkan proses **preprocessing data, training model, evaluasi model**, visualisasi pohon keputusan, serta **prediksi manual** berdasarkan input pengguna.

---

## 📊 Penjelasan Dataset

Dataset yang digunakan disimpan dalam file:

dataset.csv

Dataset ini berisi data kesehatan pasien dengan beberapa fitur (atribut) dan satu kolom target.

- **Target (label):**
  - `stroke`  
    Menunjukkan apakah pasien berpotensi mengalami stroke (misalnya 0 = Tidak, 1 = Ya)

- **Fitur (contoh umum):**
  - Usia
  - Jenis kelamin
  - Tekanan darah
  - Riwayat penyakit
  - Faktor gaya hidup
  - Dan atribut kesehatan lainnya

> ⚠️ **Catatan:**  
> File `dataset.csv` **wajib berada satu folder** dengan `app.py`, karena aplikasi membaca dataset secara langsung menggunakan:
> ```python
> pd.read_csv("dataset.csv")
> ```

---

## 🧠 Teknologi yang Digunakan

Aplikasi ini dibangun menggunakan teknologi berikut:

- **Python 3**
- **Streamlit** – Framework web untuk aplikasi data science
- **Pandas** – Manipulasi dan analisis data
- **NumPy** – Operasi numerik
- **Scikit-learn** – Machine Learning (Decision Tree, preprocessing, evaluasi)
- **Matplotlib** – Visualisasi Decision Tree

---

## 📁 Struktur Folder

Pastikan struktur folder project seperti berikut:

project-folder/
│
├── app.py
├── dataset.csv
└── README.md

---

## ▶️ Cara Menjalankan Aplikasi

### 1️⃣ Pastikan Dataset Tersedia
Pastikan file `dataset.csv` ada di folder yang sama dengan `app.py`

---

### 2️⃣ Buka Terminal
Buka terminal melalui:
- VS Code → **Terminal → New Terminal**
- Atau Command Prompt / PowerShell

Pastikan terminal berada di folder project dan terlihat file berikut:
> ```bash
app.py
dataset.csv

### 3️⃣ Install Dependency (Library yang Dibutuhkan)
Jalankan perintah berikut (cukup sekali):

python -m pip install streamlit pandas numpy scikit-learn matplotlib

### 4️⃣ Jalankan Aplikasi Streamlit
Gunakan perintah berikut:

python -m streamlit run app.py

### 5️⃣ Jika Berhasil Dijalankan
Jika berhasil, terminal akan menampilkan output seperti:

Local URL: http://localhost:8501

Aplikasi akan:
  - Terbuka otomatis di browser atau
  - Dapat dibuka manual melalui browser dengan mengunjungi:
    http://localhost:8501

## ▶️ Menghentikan Aplikasi
Untuk menghentikan aplikasi, tekan:

Ctrl + C
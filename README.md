# 🧠 Sistem Pakar Kebutuhan Tubuh


* **Nama**: Talitha Maharani Nashier
* **NIM**: H1D024098
* **Shift Baru**: C

---

## 🎯 Deskripsi Sistem

Sistem Pakar Kebutuhan Tubuh adalah aplikasi berbasis web yang digunakan untuk memberikan **rekomendasi kesehatan dan gaya hidup** berdasarkan kondisi dan kebiasaan pengguna.

Sistem ini bekerja dengan pendekatan **rule-based (berbasis aturan)** menggunakan metode **forward chaining**, di mana pengguna menjawab serangkaian pertanyaan, kemudian sistem akan menghasilkan rekomendasi yang sesuai.

---

## 🧠 Metode yang Digunakan

### 1. Forward Chaining

Metode inferensi yang digunakan adalah **forward chaining**, yaitu:

* Sistem memulai dari fakta (jawaban user)
* Mencocokkan dengan aturan (rule)
* Menghasilkan kesimpulan (rekomendasi)

---

### 2. Rule Base (Aturan IF-THEN)

Contoh aturan:

* IF tujuan = naik BB → tambah kalori & protein
* IF aktivitas rendah → tambah aktivitas fisik
* IF sering junk food → kurangi makanan cepat saji
* IF kurang tidur → perbaiki pola tidur

Aturan dapat dikombinasikan untuk menghasilkan rekomendasi yang lebih kompleks.

---

## ⚙️ Cara Kerja Sistem

1. User masuk ke halaman konsultasi

2. User menjawab beberapa pertanyaan:

   * Tujuan (naik/turun/jaga BB)
   * Pola makan
   * Aktivitas
   * Kebiasaan (junk food, tidur, dll)

3. Sistem memproses jawaban menggunakan rule-based

4. Sistem menampilkan:

   * Rekomendasi utama
   * Saran nutrisi
   * Kebiasaan yang perlu diperbaiki

---

## 🖥️ Fitur Sistem

* 🧠 Konsultasi berbasis pertanyaan
* 📋 Rekomendasi otomatis sesuai kondisi user
* 💡 Saran kesehatan & gaya hidup
* ⚡ Sistem rule-based (forward chaining)
* 📱 Tampilan responsif (desktop & mobile)
* ✨ UI modern (dark mode)

---

## 🗂️ Struktur Folder

```id="pakarstr123"
SISPAK_RESPONSIKB/
│
├── app.py
│
├── templates/
│   ├── index.html
│   ├── konsultasi.html
│   └── hasil.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

---

## ▶️ Cara Menjalankan

1. Pastikan Python sudah terinstall

2. Install Flask:

   ```
   pip install flask
   ```

3. Jalankan aplikasi:

   ```
   python app.py
   ```

4. Buka di browser:

   ```
   http://127.0.0.1:8001
   ```

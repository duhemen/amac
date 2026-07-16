# 🤖 AI Management Asisten Cerdas (AMAC) - Multi-Expert

Selamat datang di repositori **AMAC (AI Management Asisten Cerdas)**. Sistem ini adalah sebuah *Autonomous Agentic Workflow* lokal yang dirancang khusus untuk mengelola aset digital berantakan, melakukan klasifikasi makro, serta menyusun draf sintesis jurnal ilmiah standar Scopus lintas disiplin ilmu (Hukum, Ekonomi, Sosial, dan ICT) dengan gaya sitasi Harvard.

Sistem ini berjalan **100% lokal dan offline** memanfaatkan komputer ber Spesifikasi Minimum: Intel Core i5 / AMD Ryzen 5, RAM 16GB, GPU dengan 8GB demi menjaga privasi penuh atas dokumen sensitif Anda.

---

## 🏛️ Arsitektur Sistem & Dynamic Model Routing

AMAC tidak menggunakan satu model kaku, melainkan membagi tugas ke berbagai model LLM lokal di komputer Anda berdasarkan keahlian spesifik (*Mixture of Experts*) untuk mengoptimalkan penggunaan VRAM:

```text
[📂 FOLDER GADO-GADO] 
          ↓
[🛡️ TIER 1: KLASIFIKASI MAKRO] ──> Ditenagai: Phi 3.5 (3.8B) [Cepat & Ringan]
          ↓ (Memisahkan ke 5 Pilar)
 ├── ⚖️ /01_LEGAL_DAN_REGULASI  ──> Ditenagai: DeepSeek-R1 (8B) [Analisis Yuridis]
 ├── 📊 /02_EKONOMI_DAN_BISNIS  ──> Ditenagai: DeepSeek-R1 (8B) [Analisis Kuantitatif]
 ├── 🏛️ /03_SOSIAL_POLITIK      ──> Ditenagai: Qwen 2.5 (7B) [Analisis Kualitatif]
 ├── 🎨 /04_BUDAYA_AKADEMIK    ──> Ditenagai: Qwen 2.5 (7B) [Studi Literatur]
 └── 💻 /05_TEKNOLOGI_DAN_ICT   ──> Ditenagai: Qwen 2.5 Coder (14B) [Tech Architect]
          ↓
[✍️ TIER 2: SYNTHESIS ENGINE]  ──> Mengekstrak PDF/Word & Menulis Naskah Scopus
          ↓
[📝 master output]              ──> Hasil dicetak otomatis ke format Microsoft Word (.docx)
```

---

## 🛡️ Fitur Unggulan

* **Secure Sandboxing:** Memenjarakan wilayah kerja AI hanya pada direktori yang diizinkan (`Documents` & `Music`). File sistem penting Windows (`.exe`, `.dll`, `.sys`) diblokir otomatis secara otonom.
* **Multi-Format Extractor:** Mampu membaca isi teks di dalam dokumen `.pdf` dan `.docx` secara *real-time*.
* **Modern GUI Dashboard:** Antarmuka visual premium berbasis **Streamlit** dilengkapi dengan *Dynamic Progress Bar* dan animasi status pengalihan model.
* **Structured JSON Output:** Mengunci logika berpikir model kecil (Phi 3.5) menggunakan skema JSON kaku agar terhindar dari fenomena halusinasi teks berulang (*looping*).

---

## 🛠️ Prasyarat Perangkat Keras & Lunak

* **OS:** Windows 10/11 (64-bit)
* **Spesifikasi Minimum:** Intel Core i5 / AMD Ryzen 5, RAM 16GB, GPU dengan 8GB 
* **Aplikasi Pendukung:** Ollama (Host LLM Lokal) yang menjalankan model:
  * `phi3.5:3.8b`
  * `qwen2.5:7b-instruct`
  * `deepseek-r1:8b`
  * `qwen2.5-coder:14b`

---

## 🚀 Panduan Instalasi & Penggunaan

### 1. Kloning & Masuk ke Proyek
Pastikan semua file ditaruh di direktori aman Anda:
```powershell
cd C:\amac
```

### 2. Membuat & Mengaktifkan Virtual Environment
```powershell
python -m venv amac_env
.\amac_env\Scripts\Activate.ps1
```

### 3. Menginstal Seluruh Dependensi (Amunisi Proyek)
```powershell
pip install -r requirements.txt
```

### 4. Menyalakan Dashboard Visual AMAC
Pastikan aplikasi **Ollama** Anda sudah menyala di latar belakang, lalu eksekusi perintah:
```powershell
streamlit run amac_gui.py
```
Aplikasi akan otomatis terbuka di browser lokal Anda pada alamat `http://localhost:8501`.

---

## 📝 Format Output Jurnal Akhir
Setiap kali operasi selesai, AMAC akan menerbitkan berkas master bernama `Master_Jurnal_MultiModel_AMAC.docx` di folder `C:\amac\Jurnal_AMAC\` dengan struktur penulisan:
1. **Judul Ilmiah** (Hasil konseptual AI)
2. **Abstrak** (Maksimal 100 kata)
3. **Hasil dan Pembahasan** (Analisis mendalam sesuai pilar ekspertis)
4. **Daftar Pustaka Gaya Harvard** (Sitasi kaku dari ekstrak dokumen asli)

---

## 🔮 AMAC Bisa Dikembangkan Ketingkat Yang Lebih Advance

Sistem ini sangat mungkin untuk ditingkatkan ke tingkat kapabilitas yang lebih agresif:

1. **Otomatisasi Manajemen Fisik Penuh (Full Active Automation):** 
   Mengubah mode dari "Simulasi Aman" menjadi "Eksekusi Aktif" secara berkala di latar belakang (melalui koordinasi *Windows Task Scheduler* atau *Cron Job*), sehingga AMAC benar-benar memindahkan, membuat folder baru, dan merapikan file asli tanpa perlu menekan tombol GUI lagi (*Set and Forget*).

2. **Pemindaian Mendalam Lintas Sub-Direktori (Deep Recursive Screening):**
   Meningkatkan fungsi algoritma pemindai agar tidak hanya membaca halaman utama folder `Documents` dan `Music`, melainkan mampu melakukan penetrasi mendalam menerobos seluruh anak folder (sub-direktori) secara rekursif. AMAC akan melakukan *screening* massal pada seluruh file dokumen yang tersembunyi di dalam folder terdalam sekalipun tanpa ada yang terlewat.

3. **Integrasi Transkripsi Multimedia Otomatis:**
   Memanfaatkan pustaka `faster-whisper` yang sudah ada di sistem Emen untuk melakukan transkripsi suara lokal pada file `.mp3`/`.mp4` (rekaman kuliah/rapat), lalu menyuapkan teks hasil transkripsinya ke dalam *Synthesis Engine* untuk dibuatkan jurnal Scopus secara otonom.

---
*Dikembangkan dengan penuh dedikasi By Yourself - Ingat LUCA sebagai AI Knowledge Management System masa depan.* 😎🤙

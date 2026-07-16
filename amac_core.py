import os
import json
import shutil
import pdfplumber
from docx import Document
from ollama import Client

# =====================================================================
# 🛡️ 1. AMAC SECURE CONFIGURATION (SANDBOX)
# =====================================================================
# Folder SUMBER asli milik Emen yang akan dipindai
DOKUMEN_EMEN = r"C:\Users\muham\Documents"
MUSIK_EMEN = r"C:\Users\muham\Music"

# Folder TUJUAN pengarsipan rapi di dalam Sandbox
WATCH_DIR = r"C:\amac\input_berkas"
LOG_DIR = r"C:\amac\Jurnal_AMAC"

PILARS = {
    "LEGAL": os.path.join(WATCH_DIR, "01_LEGAL_DAN_REGULASI"),
    "EKONOMI": os.path.join(WATCH_DIR, "02_EKONOMI_DAN_BISNIS"),
    "SOSPOL": os.path.join(WATCH_DIR, "03_SOSIAL_POLITIK"),
    "BUDAYA": os.path.join(WATCH_DIR, "04_BUDAYA_AKADEMIK"),
    "ICT": os.path.join(WATCH_DIR, "05_TEKNOLOGI_DAN_ICT"),
    "MULTIMEDIA": os.path.join(WATCH_DIR, "06_MULTIMEDIA_HIBURAN")
}

# Pastikan semua folder tujuan tercipta otomatis di PC Emen
for path in PILARS.values():
    os.makedirs(path, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# Hubungkan ke Ollama Lokal Emen v0.6.2
ollama_client = Client(host='http://localhost:11434')

# =====================================================================
# 🧠 2. DYNAMIC MODEL ROUTING (STRATEGI MULTI-PAKAR AMAC)
# =====================================================================
# Membagi tugas ke model Ollama Emen yang paling pas dengan spesifikasi & VRAM RTX 4060
MODEL_ROUTING = {
    "KLASIFIKASI": "phi3.5:3.8b",           # Otak kecil & kilat untuk sortir berkas
    "LEGAL": "deepseek-r1:8b",              # Otak penalaran mendalam untuk Dokumen Hukum
    "EKONOMI": "deepseek-r1:8b",            # Otak penalaran mendalam untuk Data Keuangan
    "SOSPOL": "qwen2.5:7b-instruct",        # Otak bahasa mantap untuk Isu Sosial
    "BUDAYA": "qwen2.5:7b-instruct",        # Otak akademik umum untuk Sosial-Budaya
    "ICT": "qwen2.5-coder:14b"              # Otak Dewa Koding untuk file skrip & teknologi
}

# =====================================================================
# 📖 3. AMAC CORE FUNCTIONS
# =====================================================================
def ekstrak_konten(file_path, ext):
    """Membaca isi berkas dengan aman berdasarkan jenisnya (PDF, DOCX, TXT)"""
    if ext == '.pdf':
        try:
            with pdfplumber.open(file_path) as pdf:
                teks = "".join([page.extract_text() or "" for page in pdf.pages[:2]])
                return teks[:1500]
        except:
            return "Gagal membaca konten PDF."
    elif ext == '.docx':
        try:
            doc = Document(file_path)
            teks = "\n".join([p.text for p in doc.paragraphs[:20]])
            return teks[:1500]
        except:
            return "Gagal membaca konten Word DOCX."
    elif ext in ['.mp3', '.mp4']:
        return f"File multimedia bertipe {ext}."
    else:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()[:1500]
        except:
            return "Berkas non-teks atau format biner."

def susun_jurnal_scopus(nama_file, pilar, konten):
    """Modul Spesialis AMAC yang memilih Otak AI secara otomatis berdasarkan Pilar"""
    model_terpilih = MODEL_ROUTING.get(pilar, "qwen2.5:7b-instruct")
    print(f"🧠 AMAC Ahli: Mengaktifkan otak [{model_terpilih}] untuk pilar [{pilar}]...")
    
    prompt_jurnal = f"""
    Bertindaklah sebagai Profesor Riset Senior Spesialis bidang {pilar}. 
    Buatlah sintesis literatur ilmiah standar Scopus berdasarkan dokumen berikut:
    Nama Berkas: {nama_file}
    Konten Berkas: {konten}
    
    Tuliskan dalam struktur formal berikut:
    1. JUDUL ILMIAH (Relevan dengan konteks berkas)
    2. ABSTRAK (Maksimal 100 kata)
    3. HASIL DAN PEMBAHASAN (Analisis tajam, kritis, mendalam sesuai kepakaran Anda)
    4. DAFTAR PUSTAKA GAYA HARVARD (Ekstrak nama penulis/lembaga, tahun, dan judul dokumen tersebut).
    """
    try:
        response = ollama_client.generate(model=model_terpilih, prompt=prompt_jurnal)
        return response['response']
    except Exception as e:
        return f"Gagal menyusun jurnal riset oleh {model_terpilih}. Eror: {str(e)}"

# =====================================================================
# 🚀 4. MAIN RUNNER (AUTOMATION ENGINES)
# =====================================================================
def jalankan_amac():
    print("AMAC v2.0: Memulai analisis otonom Multi-Expert...")
    
    file_targets = []
    # Membaca folder Documents Emen (Maksimal 5 file awal untuk uji coba)
    if os.path.exists(DOKUMEN_EMEN):
        doc_files = [os.path.join(DOKUMEN_EMEN, f) for f in os.listdir(DOKUMEN_EMEN) if os.path.isfile(os.path.join(DOKUMEN_EMEN, f))]
        file_targets.extend(doc_files[:5])
        
    # Membaca folder Music Emen (Maksimal 5 file awal untuk uji coba)
    if os.path.exists(MUSIK_EMEN):
        music_files = [os.path.join(MUSIK_EMEN, f) for f in os.listdir(MUSIK_EMEN) if os.path.isfile(os.path.join(MUSIK_EMEN, f))]
        file_targets.extend(music_files[:5])

    if not file_targets:
        print("🤖 AMAC: Folder Documents dan Music Emen kosong. Tidak ada aset untuk dikelola.")
        return

    # Membuat file master laporan gabungan
    doc_laporan = Document()
    doc_laporan.add_heading('🤖 Master Jurnal: AI Management Asisten Cerdas (AMAC) Multi-Model', 0)
    doc_laporan.add_paragraph("Laporan otonom berbasis kecocokan spesifikasi pilar ilmu per berkas.\n")

    print(f"📂 AMAC: Menemukan {len(file_targets)} berkas. Memulai pembagian tugas...")

    for file_path in file_targets:
        file_name = os.path.basename(file_path)
        nama_awal, ext = os.path.splitext(file_name)
        ext = ext.lower()
        
        # Keamanan Sandbox: Lewati file sampah sistem Windows secara otonom
        if ext in ['.exe', '.dll', '.sys', '.msi', '.bat', '.ini', '.lnk']:
            continue
            
        print(f"\n🔍 AMAC: Membaca teks berkas -> {file_name}")
        konten = ekstrak_konten(file_path, ext)
        
        # Aturan Khusus File Suara/Video
        if ext in ['.mp3', '.mp4']:
            pilar_terpilih = "MULTIMEDIA"
        else:
            model_sortir = MODEL_ROUTING["KLASIFIKASI"]
            prompt_klasifikasi = f"""
            Analisis nama berkas dan konten berikut:
            Nama Berkas: {file_name}
            Konten Sekilas: {konten[:500]}
            
            Wajib klasifikasikan berkas ini ke salah satu kategori ini: LEGAL, EKONOMI, SOSPOL, BUDAYA, atau ICT.
            Berikan jawaban Anda dalam format JSON kaku seperti contoh berikut:
            {{"pilar": "LEGAL"}}
            """
            try:
                # Menambahkan parameter format='json' agar Ollama mengunci output AI
                response = ollama_client.generate(model=model_sortir, prompt=prompt_klasifikasi, format='json')
                
                # Membaca hasil JSON secara aman
                data_json = json.loads(response['response'])
                pilar_terpilih = data_json.get("pilar", "BUDAYA").strip().upper()
                
            except Exception as e:
                print(f"⚠️ Gagal panggil JSON LLM: {str(e)}")
                pilar_terpilih = "BUDAYA"
        
        print(f"🎯 Rencana Penataan: {file_name} => Disortir ke [{pilar_terpilih}]")
        
        # 🌟 EKSEKUSI TIER 2: Memanggil AI Pakar Spesifik untuk Menulis Jurnal Scopus
        hasil_studi = ""
        if pilar_terpilih != "MULTIMEDIA":
            hasil_studi = susun_jurnal_scopus(file_name, pilar_terpilih, konten)
        else:
            hasil_studi = f"Berkas hiburan multimedia Emen. Rencana diarsipkan ke folder: {PILARS['MULTIMEDIA']}"

        # Tulis ke file laporan Word
        doc_laporan.add_heading(f"📄 Berkas: {file_name}", level=1)
        doc_laporan.add_paragraph(f"📌 Klasifikasi Pilar: {pilar_terpilih}")
        doc_laporan.add_paragraph(f"📝 Karya Jurnal Ilmiah:\n{hasil_studi}")
        doc_laporan.add_paragraph("-" * 50)

    # Simpan laporan final simulasi
    output_laporan = os.path.join(LOG_DIR, "Master_Jurnal_MultiModel_AMAC.docx")
    doc_laporan.save(output_laporan)
    print(f"\n✨ AMAC OPERASI SELESAI: Master Laporan Jurnal Sukses Diterbitkan di -> {output_laporan}")

if __name__ == "__main__":
    jalankan_amac()

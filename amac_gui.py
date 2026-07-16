import streamlit as st
import os
import json
import time

# Setelan Halaman Utama Dashboard AMAC
st.set_page_config(page_title="AMAC Dashboard", page_icon="🤖", layout="wide")

CONFIG_FILE = "amac_gui_config.json"

# Fungsi Memuat Pengaturan yang Tersimpan
def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return {
        "DOKUMEN_EMEN": r"C:\Users\muham\Documents",
        "MUSIK_EMEN": r"C:\Users\muham\Music",
        "SYSTEM_PROMPT": "Bertindaklah sebagai Profesor Riset Senior. Buatlah sintesis literatur ilmiah standar Scopus.",
        "JADWAL": "Manual (Sesuai Klik)"
    }

# Fungsi Menyimpan Pengaturan Baru
def save_config(config_data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config_data, f, indent=4)

config = load_config()

# =====================================================================
# 🖥️ TAMPILAN HEADER DASHBOARD
# =====================================================================
st.title("🤖 AI Management Asisten Cerdas (AMAC) Dashboard")
st.markdown("Selamat siang, **Emen**! Kelola aset digital, kustomisasi prompt, dan atur otomatisasi lokal Anda di sini.")
st.divider()

# Membagi Halaman Menjadi 2 Kolom Besar
col_kiri, col_kanan = st.columns(2)

with col_kiri:
    st.header("📂 1. Konfigurasi Sandbox & Direktori")
    doc_path = st.text_input("Jalur Folder Dokumen (Documents):", config["DOKUMEN_EMEN"])
    music_path = st.text_input("Jalur Folder Musik/Video (Music):", config["MUSIK_EMEN"])
    
    st.header("🧠 2. Kustomisasi Brain Prompt AMAC")
    custom_prompt = st.text_area(
        "Kustomisasi Perintah Penulisan Jurnal (System Prompt):", 
        value=config["SYSTEM_PROMPT"], 
        height=150
    )

with col_kanan:
    st.header("📅 3. Event-Based Automation (Scheduler)")
    pilihan_jadwal = st.selectbox(
        "Pilih Frekuensi Eksekusi Otomatis Latar Belakang:",
        ["Manual (Sesuai Klik)", "Harian (Setiap Jam 23:00)", "Mingguan (Minggu 23:00)"],
        index=["Manual (Sesuai Klik)", "Harian (Setiap Jam 23:00)", "Mingguan (Minggu 23:00)"].index(config["JADWAL"])
    )
    
    if pilihan_jadwal != "Manual (Sesuai Klik)":
        st.info(f"ℹ️ AMAC akan didaftarkan ke Windows Task Scheduler untuk berjalan otomatis setiap {pilihan_jadwal}.")
    else:
        st.warning("⚠️ Mode Manual terpilih. AMAC hanya berjalan jika Anda menekan tombol di bawah.")

    st.divider()
    st.header("🚀 4. Pusat Kendali Operasi")
    
    # Tombol Simpan Konfigurasi
    if st.button("💾 Simpan Semua Konfigurasi", use_container_width=True):
        config["DOKUMEN_EMEN"] = doc_path
        config["MUSIK_EMEN"] = music_path
        config["SYSTEM_PROMPT"] = custom_prompt
        config["JADWAL"] = pilihan_jadwal
        save_config(config)
        st.success("🎉 Konfigurasi AMAC Berhasil Disimpan ke Sistem!")

    # Tombol Eksekusi Instan Secara Otonom dengan INDIKATOR KEMAJUAN (PROGRESS BAR)
    if st.button("⚡ Jalankan Operasi AMAC Sekarang", type="primary", use_container_width=True):
        st.info("🤖 AMAC v2.0: Membangunkan mesin Multi-Expert di latar belakang...")
        
        # Wadah status teks & progress bar visual
        baris_status = st.empty()
        bilah_kemajuan = st.progress(0)
        
        with st.status("🧠 AMAC sedang memproses berkas asli Emen...", expanded=True) as status_box:
            
            baris_status.markdown("🔄 *Mengaktifkan Virtual Environment & memicu skrip `amac_core.py`...*")
            bilah_kemajuan.progress(0.3)
            
            try:
                import subprocess
                # 🌟 KUNCI SUKSES: GUI mengeksekusi file mesin utama secara nyata!
                env_kustom = os.environ.copy()
                env_kustom["PYTHONIOENCODING"] = "utf-8"
                
                # Tambahkan env=env_kustom di dalam subprocess
                proses = subprocess.run(
                    [r"amac_env\Scripts\python.exe", "amac_core.py"], 
                    capture_output=True, 
                    text=True, 
                    encoding='utf-8',
                    env=env_kustom  # <--- Suntikkan konfigurasi sakti di sini
                )
                
                bilah_kemajuan.progress(0.8)
                
                # Memeriksa apakah mesin utama berhasil atau eror
                if proses.returncode == 0:
                    status_box.update(label="✨ Seluruh analisis dokumen selesai!", state="complete", expanded=False)
                    bilah_kemajuan.progress(1.0)
                    baris_status.empty()
                    
                    # Memunculkan selebrasi balon terbang!
                    st.balloons()
                    st.success("🎉 OPERASI SUKSES! Master laporan riset Scopus terbaru berhasil diterbitkan.")
                    
                    # Menampilkan catatan kaki log terminal asli dari latar belakang ke layar web Emen
                    with st.expander("📝 Intip Laporan Kerja Terminal AMAC"):
                        st.code(proses.stdout)
                else:
                    status_box.update(label="❌ Terjadi gangguan pada mesin AI", state="error", expanded=True)
                    st.error(f"Mesin utama melapor eror:\n{proses.stderr}")
                    
            except Exception as e:
                status_box.update(label="❌ Gagal memicu subsistem", state="error")
                st.error(f"Gagal menghubungkan GUI ke mesin karena: {str(e)}")

import streamlit as st

st.set_page_config(
    page_title="Personal Dashboard", 
    page_icon="😼", 
    layout="wide"
)

# --- TEMA WARNA BIRU & FIX DARK MODE HP ---
st.markdown("""
    <style>
    :root {
        color-scheme: light !important;
    }
    .stApp {
        background-color: #f0f7ff !important;
        color: #111827 !important;
    }
    [data-testid="stSidebar"] {
        background-color: #1e3a8a !important;
    }
    [data-testid="stSidebar"] * {
        color: #ffffff !important;
    }
    h1, h2, h3 {
        color: #1e40af !important;
    }
    .stButton>button {
        background-color: #2563eb !important;
        color: white !important;
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# --- FILE SIMPANAN ---
FILE_TASK = "tugas.txt"
FILE_KEUANGAN = "ada.txt"
FILE_JADWAL = "jadwal.txt"
FILE_MENGAJI = "mengaji.txt"

# --- FUNGSI BACA & SIMPAN FILE ---
def muat_tugas():
    daftar = []
    try:
        with open(FILE_TASK, "r", encoding="utf-8") as file:
            for baris in file.readlines():
                daftar.append(baris.strip())
    except FileNotFoundError:
        pass
    return daftar

def simpan_tugas(daftar):
    with open(FILE_TASK, "w", encoding="utf-8") as file:
        for tugas in daftar:
            file.write(f"{tugas}\n")

def muat_adalah():
    daftar = []
    try:
        with open(FILE_KEUANGAN, "r", encoding="utf-8") as file:
            for baris in file.readlines():
                bagian = baris.strip().split(",")
                if len(bagian) == 4:
                    daftar.append({
                        "jenis": bagian[0],
                        "kategori": bagian[1],
                        "nominal": int(bagian[2]),
                        "ket": bagian[3]
                    })
    except FileNotFoundError:
        pass
    return daftar

def save_adalah(daftar):
    with open(FILE_KEUANGAN, "w", encoding="utf-8") as file:
        for item in daftar:
            file.write(f"{item['jenis']},{item['kategori']},{item['nominal']},{item['ket']}\n")

def muat_jadwal():
    daftar = []
    try:
        with open(FILE_JADWAL, "r", encoding="utf-8") as file:
            for baris in file.readlines():
                bagian = baris.strip().split(",")
                if len(bagian) == 5:
                    daftar.append({
                        "hari": bagian[0],
                        "jam_mulai": bagian[1],
                        "jam_selesai": bagian[2],
                        "kategori": bagian[3],
                        "kegiatan": bagian[4]
                    })
    except FileNotFoundError:
        pass
    return daftar

def simpan_jadwal(daftar):
    with open(FILE_JADWAL, "w", encoding="utf-8") as file:
        for item in daftar:
            file.write(f"{item['hari']},{item['jam_mulai']},{item['jam_selesai']},{item['kategori']},{item['kegiatan']}\n")

def muat_mengaji():
    daftar = []
    try:
        with open(FILE_MENGAJI, "r", encoding="utf-8") as file:
            for baris in file.readlines():
                bagian = baris.strip().split(",")
                if len(bagian) == 4:
                    daftar.append({
                        "surah": bagian[0],
                        "ayat": bagian[1],
                        "juz": bagian[2],
                        "ket": bagian[3]
                    })
    except FileNotFoundError:
        pass
    return daftar

def simpan_mengaji(daftar):
    with open(FILE_MENGAJI, "w", encoding="utf-8") as file:
        for item in daftar:
            file.write(f"{item['surah']},{item['ayat']},{item['juz']},{item['ket']}\n")


# --- INISIALISASI SESSION STATE ---
if "daftar_tugas" not in st.session_state:
    st.session_state.daftar_tugas = muat_tugas()

if "daftar_adalah" not in st.session_state:
    st.session_state.daftar_adalah = muat_adalah()

if "daftar_jadwal" not in st.session_state:
    st.session_state.daftar_jadwal = muat_jadwal()

if "daftar_mengaji" not in st.session_state:
    st.session_state.daftar_mengaji = muat_mengaji()


# --- SIDEBAR ---
with st.sidebar:
    st.title("😼 Portal Saya")
    nama = st.text_input("Nama Pengguna:", value="Raihan")
    
    st.markdown("---")
    st.subheader("📌 Menu Utama")
    # To-Do List diletakkan paling depan agar menjadi halaman default/utama saat web dibuka
    menu = st.radio("Pilih Tampilan:", ["📝 To-Do List", "📖 Catatan Mengaji", "📅 Jadwal Harian", "💰 My Mine Gw"])
    
    st.markdown("---")
    st.caption("⚡ **Ringkasan Cepat**")
    st.write(f"• Tugas Tersisa: **{len(st.session_state.daftar_tugas)}**")
    st.write(f"• Total Terakhir Mengaji: **{len(st.session_state.daftar_mengaji)} Entri**")
    st.write(f"• Total Agenda: **{len(st.session_state.daftar_jadwal)}**")


# ==========================================
# MENU 1: TO-DO LIST (HALAMAN UTAMA)
# ==========================================
if menu == "📝 To-Do List":
    st.title("📝 Manajemen Tugas Harian")

    with st.container(border=True):
        st.subheader("➕ Tambah Tugas Baru")
        with st.form("form_tugas", clear_on_submit=True):
            col_input, col_btn = st.columns([0.8, 0.2])
            tugas_baru = col_input.text_input("Aktivitas yang akan dilakukan:")
            tombol_tambah = col_btn.form_submit_button("Simpan Tugas", use_container_width=True)

            if tombol_tambah and tugas_baru:
                st.session_state.daftar_tugas.append(tugas_baru)
                simpan_tugas(st.session_state.daftar_tugas)
                st.success(f"Tugas '{tugas_baru}' berhasil ditambahkan!")
                st.rerun()

    st.write("")
    st.subheader("📋 Daftar Tugas Saat Ini")

    if not st.session_state.daftar_tugas:
        st.info("Tidak ada tugas tersisa. Waktunya bersantai! 😎")
    else:
        for index, tugas in enumerate(st.session_state.daftar_tugas):
            with st.container(border=True):
                col1, col2 = st.columns([0.9, 0.1])
                col1.markdown(f"**{index + 1}.** {tugas}")

                if col2.button("🗑️", key=f"del_{index}"):
                    st.session_state.daftar_tugas.pop(index)
                    simpan_tugas(st.session_state.daftar_tugas)
                    st.rerun()


# ==========================================
# MENU 2: CATATAN MENGAJI
# ==========================================
elif menu == "📖 Catatan Mengaji":
    st.title("📖 iqra'")
    st.caption("Simpan bacaan terakhirmu agar tidak lupa besok!")

    if st.session_state.daftar_mengaji:
        terakhir = st.session_state.daftar_mengaji[-1]
        with st.container(border=True):
            st.subheader("📌 Bacaan Terakhir Kamu")
            c1, c2, c3 = st.columns(3)
            c1.metric("📖 Surah", terakhir["surah"])
            c2.metric("🔢 Ayat Terakhir", f"Ayat {terakhir['ayat']}")
            c3.metric("📚 Juz", f"Juz {terakhir['juz']}")
            if terakhir["ket"] != "-":
                st.info(f"💡 **Catatan:** {terakhir['ket']}")
    else:
        st.info("Belum ada data bacaan. Yuk mulai catat bacaan pertama kamu!")

    st.write("")

    with st.container(border=True):
        st.subheader("➕ Update Bacaan Hari Ini")
        with st.form("form_mengaji", clear_on_submit=True):
            col_a, col_b, col_c = st.columns([0.4, 0.3, 0.3])
            surah = col_a.text_input("Nama Surah:", placeholder="Contoh: Al-Baqarah")
            ayat = col_b.number_input("Sampai Ayat ke-:", min_value=1, value=1, step=1)
            juz = col_c.number_input("Juz ke-:", min_value=1, max_value=30, value=1, step=1)
            
            keterangan = st.text_input("Catatan Tambahan (opsional):", placeholder="Contoh: Lanjut besok ba'da Subuh")
            tombol_simpan = st.form_submit_button("💾 Simpan Bacaan", use_container_width=True)

            if tombol_simpan and surah:
                data_baru = {
                    "surah": surah,
                    "ayat": str(ayat),
                    "juz": str(juz),
                    "ket": keterangan if keterangan else "-"
                }
                st.session_state.daftar_mengaji.append(data_baru)
                simpan_mengaji(st.session_state.daftar_mengaji)
                st.success("Catatan bacaan mengaji berhasil disimpan!")
                st.rerun()

    st.write("")
    st.subheader("📜 Riwayat Bacaan")

    if not st.session_state.daftar_mengaji:
        st.caption("Belum ada riwayat bacaan.")
    else:
        for idx, item in reversed(list(enumerate(st.session_state.daftar_mengaji))):
            with st.container(border=True):
                c1, c2, c3, c4 = st.columns([0.35, 0.25, 0.3, 0.1])
                c1.markdown(f"📖 **Surah {item['surah']}**")
                c2.markdown(f"🔢 Ayat {item['ayat']} (Juz {item['juz']})")
                c3.caption(f"📝 {item['ket']}")
                
                if c4.button("🗑️", key=f"del_ngaji_{idx}"):
                    st.session_state.daftar_mengaji.pop(idx)
                    simpan_mengaji(st.session_state.daftar_mengaji)
                    st.rerun()


# ==========================================
# MENU 3: JADWAL HARIAN
# ==========================================
elif menu == "📅 Jadwal Harian":
    st.title("📅 Manajemen Jadwal & Waktu")
    st.caption("Atur ritme harianmu antara kuliah, kerja, dan waktu pribadi.")

    with st.container(border=True):
        st.subheader("➕ Tambah Agenda Baru")
        with st.form("form_jadwal", clear_on_submit=True):
            col_hari, col_kat = st.columns(2)
            hari = col_hari.selectbox("Hari:", ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"])
            kategori = col_kat.selectbox("Kategori:", ["🎓 Kuliah", "💼 Kerja", "📚 Belajar", "🏠 Pribadi", "😴 Istirahat"])
            
            col_jam1, col_jam2 = st.columns(2)
            jam_mulai = col_jam1.time_input("Jam Mulai:")
            jam_selesai = col_jam2.time_input("Jam Selesai:")
            
            kegiatan = st.text_input("Nama Kegiatan/Mata Kuliah/Shift Kerja:", placeholder="Contoh: Pemrograman Web / Shift Pagi")
            tombol_jadwal = st.form_submit_button("💾 Simpan Jadwal", use_container_width=True)

            if tombol_jadwal and kegiatan:
                data_baru = {
                    "hari": hari,
                    "jam_mulai": jam_mulai.strftime("%H:%M"),
                    "jam_selesai": jam_selesai.strftime("%H:%M"),
                    "kategori": kategori,
                    "kegiatan": kegiatan
                }
                st.session_state.daftar_jadwal.append(data_baru)
                simpan_jadwal(st.session_state.daftar_jadwal)
                st.success(f"Jadwal '{kegiatan}' berhasil disimpan!")
                st.rerun()

    st.write("")
    st.subheader("📆 Agenda Mingguan Kamu")

    hari_dipilih = st.radio(
        "Pilih Hari untuk Dilihat:", 
        ["Semua", "Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"],
        horizontal=True
    )

    jadwal_tampil = st.session_state.daftar_jadwal
    if hari_dipilih != "Semua":
        jadwal_tampil = [j for j in st.session_state.daftar_jadwal if j["hari"] == hari_dipilih]

    if not jadwal_tampil:
        st.info("Belum ada jadwal untuk hari ini.")
    else:
        for idx, item in enumerate(st.session_state.daftar_jadwal):
            if hari_dipilih == "Semua" or item["hari"] == hari_dipilih:
                with st.container(border=True):
                    c1, c2, c3, c4 = st.columns([0.2, 0.25, 0.45, 0.1])
                    c1.markdown(f"🗓️ **{item['hari']}**")
                    c2.caption(f"⏰ {item['jam_mulai']} - {item['jam_selesai']}")
                    c3.markdown(f"**{item['kategori']}** | {item['kegiatan']}")
                    
                    if c4.button("🗑️", key=f"del_jdwl_{idx}"):
                        st.session_state.daftar_jadwal.pop(idx)
                        simpan_jadwal(st.session_state.daftar_jadwal)
                        st.rerun()


# ==========================================
# MENU 4: KEUANGAN BULANAN
# ==========================================
elif menu == "💰 My Mine Gw":
    st.title("💰 Pengelola Keuangan Bulanan")

    total_masuk = sum(item["nominal"] for item in st.session_state.daftar_adalah if item["jenis"] == "Pemasukan")
    total_keluar = sum(item["nominal"] for item in st.session_state.daftar_adalah if item["jenis"] == "Pengeluaran")
    sisa_saldo = total_masuk - total_keluar

    with st.container(border=True):
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Pemasukan", f"Rp {total_masuk:,}")
        col2.metric("Total Pengeluaran", f"Rp {total_keluar:,}")
        col3.metric("Sisa Saldo", f"Rp {sisa_saldo:,}")

    st.write("")

    with st.container(border=True):
        st.subheader("➕ Catat Transaksi Baru")
        with st.form("form_keuangan", clear_on_submit=True):
            col_a, col_b, col_c = st.columns([0.3, 0.3, 0.4])
            jenis = col_a.selectbox("Jenis Transaksi:", ["Pengeluaran", "Pemasukan"])
            kategori = col_b.selectbox("Kategori:", ["Makan/Minum", "Transportasi", "Belanja", "Gaji/Uang Saku", "Hiburan", "Lainnya"])
            nominal = col_c.number_input("Nominal (Rp):", min_value=0, step=5000)
            
            keterangan = st.text_input("Keterangan Tambahan:")
            tombol_simpan = st.form_submit_button("💾 Simpan Catatan Keuangan", use_container_width=True)

            if tombol_simpan and nominal > 0:
                data_baru = {
                    "jenis": jenis,
                    "kategori": kategori,
                    "nominal": nominal,
                    "ket": keterangan if keterangan else "-"
                }
                st.session_state.daftar_adalah.append(data_baru)
                save_adalah(st.session_state.daftar_adalah)
                st.success("Transaksi berhasil dicatat!")
                st.rerun()

    st.write("")
    st.subheader("📜 Riwayat Transaksi")

    if not st.session_state.daftar_adalah:
        st.info("Belum ada catatan transaksi.")
    else:
        for idx, item in enumerate(st.session_state.daftar_adalah):
            with st.container(border=True):
                c1, c2, c3, c4 = st.columns([0.2, 0.25, 0.45, 0.1])
                
                if item["jenis"] == "Pemasukan":
                    c1.markdown("🟢 **Pemasukan**")
                else:
                    c1.markdown("🔴 **Pengeluaran**")
                
                c2.caption(f"🏷️ {item['kategori']}")
                c3.markdown(f"**Rp {item['nominal']:,}** _({item['ket']})_")
                
                if c4.button("🗑️", key=f"del_uang_{idx}"):
                    st.session_state.daftar_adalah.pop(idx)
                    save_adalah(st.session_state.daftar_adalah)
                    st.rerun()
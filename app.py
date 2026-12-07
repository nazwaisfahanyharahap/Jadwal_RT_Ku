
import streamlit as st

# Pengaturan halaman
st.set_page_config(
    page_title="Jadwal RT Ku",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Data kegiatan
kegiatan = [
    ["2 Desember", "Rabu", "Posyandu", "08.00-11.00", "Posyandu RT"],
    ["5 Desember", "Sabtu", "Pengajian", "19.30-21.00", "Rumah Pak Andi"],
    ["6 Desember", "Minggu", "Senam", "16.00-17.00", "Lapangan RT"],
    ["12 Desember", "Sabtu", "Pengajian", "19.30-21.00", "Rumah Pak Budi"],
    ["13 Desember", "Minggu", "Senam", "16.00-17.00", "Lapangan RT"],
    ["19 Desember", "Sabtu", "Pengajian", "19.30-21.00", "Rumah Pak Candra"],
    ["20 Desember", "Minggu", "Senam", "16.00-17.00", "Lapangan RT"],
    ["26 Desember", "Sabtu", "Pengajian", "19.30-21.00", "Rumah Pak Dedi"],
    ["27 Desember", "Minggu", "Senam", "16.00-17.00", "Lapangan RT"]
]

# Data gotong royong
gotong_royong = {
    "tanggal": "27 Desember 2026",
    "hari": "Minggu",
    "waktu": "08.00-11.00 WIB",
    "tempat": "Lingkungan RT",
    "kegiatan": "Membersihkan lingkungan RT"
}

# Data kelompok ronda
ronda = [
    ["Kelompok 1", "Andi, Budi, Candra", "1, 8, 15, 22, 29"],
    ["Kelompok 2", "Dedi, Eko, Fajar", "2, 9, 16, 23, 30"],
    ["Kelompok 3", "Gilang, Hendra, Irfan", "3, 10, 17, 24, 31"],
    ["Kelompok 4", "Joko, Rian, Wahyu", "4, 11, 18, 25"],
    ["Kelompok 5", "Arif, Bayu, Dimas", "5, 12, 19, 26"],
    ["Kelompok 6", "Ilham, Kevin, Reza", "6, 13, 20, 27"],
    ["Kelompok 7", "Rizky, Taufik, Yoga", "7, 14, 21, 28"]
]

# Menu samping
st.sidebar.title("🏡 Jadwal RT Ku")
menu = st.sidebar.radio(
    "Menu",
    ["Beranda", "Jadwal Kegiatan", "Gotong Royong", "Jadwal Ronda"]
)

# ==================================================
# BAGIAN 1 - BERANDA
# ==================================================

if menu == "Beranda":

    st.title("🏡 JADWAL RT KU")
    st.subheader("Informasi Kegiatan dan Jadwal Warga")
    st.header("Desember 2026")

    st.divider()

    st.subheader("Selamat Datang!")
    st.write(
        "Selamat datang di aplikasi Jadwal RT Ku. "
        "Aplikasi ini membantu warga melihat jadwal kegiatan "
        "dan petugas ronda selama satu bulan."
    )

    kolom1, kolom2, kolom3 = st.columns(3)

    kolom1.metric("Kegiatan Rutin", "3")
    kolom2.metric("Kelompok Ronda", "7")
    kolom3.metric("Petugas Ronda", "21")

    st.divider()

    st.subheader("Informasi Kegiatan")

    st.info("🏥 Posyandu - 2 Desember 2026")
    st.info("📖 Pengajian - Setiap Sabtu")
    st.info("🤸 Senam Bersama - Setiap Minggu sore")
    st.info("🧹 Gotong Royong - 27 Desember 2026")
    st.info("🌙 Ronda Malam - Setiap malam")


# ==================================================
# BAGIAN 2 - JADWAL KEGIATAN
# ==================================================

elif menu == "Jadwal Kegiatan":

    st.title("📅 Jadwal Kegiatan Warga")
    st.write("Seluruh kegiatan bulan Desember 2026.")

    for data in kegiatan:

        with st.container(border=True):

            st.subheader(data[2])
            st.write(f"{data[0]} 2026 ({data[1]})")
            st.write(f"Waktu: {data[3]} WIB")
            st.write(f"Tempat: {data[4]}")


# ==================================================
# BAGIAN 3 - GOTONG ROYONG
# ==================================================

elif menu == "Gotong Royong":

    st.title("🧹 Jadwal Gotong Royong")
    st.write("Kegiatan kerja bakti bersama warga.")

    with st.container(border=True):

        st.subheader("Kerja Bakti Lingkungan RT")
        st.write(
            f"Tanggal: {gotong_royong['hari']}, "
            f"{gotong_royong['tanggal']}"
        )
        st.write(f"Waktu: {gotong_royong['waktu']}")
        st.write(f"Tempat: {gotong_royong['tempat']}")
        st.write(f"Kegiatan: {gotong_royong['kegiatan']}")


# ==================================================
# BAGIAN 4 - JADWAL RONDA
# ==================================================

elif menu == "Jadwal Ronda":

    st.title("🌙 Jadwal Ronda Malam")
    st.info("Waktu ronda: 22.00-05.00 WIB")
    st.write("Setiap kelompok terdiri dari tiga orang.")

    for data in ronda:

        with st.container(border=True):

            st.subheader(data[0])
            st.write(f"Petugas: {data[1]}")
            st.write(f"Tanggal bertugas: {data[2]} Desember 2026")

    st.caption(
        "Terima kasih kepada warga yang bertugas "
        "menjaga keamanan lingkungan."
    )

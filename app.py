
import streamlit as st

st.set_page_config(
    page_title="Jadwal RT Ku",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Warna tampilan
st.markdown("""
<style>
.stApp {
    background-color: #F0F7FF;
}
[data-testid="stSidebar"] {
    background-color: #DCEEFF;
}
.judul {
    background-color: #D6E9FF;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: #315B85;
}
.kartu {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 12px;
    border: 1px solid #D6E9FF;
}
</style>
""", unsafe_allow_html=True)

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

# Beranda
if menu == "Beranda":

    st.markdown("""
    <div class="judul">
        <h1>🏡 JADWAL RT KU</h1>
        <p>Informasi Kegiatan dan Jadwal Warga</p>
        <h3>Desember 2026</h3>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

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

    st.subheader("Informasi Kegiatan")

    st.markdown("""
    <div class="kartu">🏥 <b>Posyandu</b><br>2 Desember 2026</div>
    <div class="kartu">📖 <b>Pengajian</b><br>Setiap Sabtu</div>
    <div class="kartu">🤸 <b>Senam Bersama</b><br>Setiap Minggu sore</div>
    <div class="kartu">🧹 <b>Gotong Royong</b><br>27 Desember 2026</div>
    <div class="kartu">🌙 <b>Ronda Malam</b><br>Setiap malam</div>
    """, unsafe_allow_html=True)

# Jadwal kegiatan
elif menu == "Jadwal Kegiatan":

    st.title("📅 Jadwal Kegiatan Warga")
    st.write("Seluruh kegiatan bulan Desember 2026.")

    for data in kegiatan:
        st.markdown(f"""
        <div class="kartu">
            <h3>{data[2]}</h3>
            <b>{data[0]} 2026 ({data[1]})</b><br>
            Waktu: {data[3]} WIB<br>
            Tempat: {data[4]}
        </div>
        """, unsafe_allow_html=True)

# Gotong royong
elif menu == "Gotong Royong":

    st.title("🧹 Jadwal Gotong Royong")
    st.write("Kegiatan kerja bakti bersama warga.")

    st.markdown(f"""
    <div class="kartu">
        <h3>Kerja Bakti Lingkungan RT</h3>
        Tanggal: {gotong_royong["hari"]}, {gotong_royong["tanggal"]}<br>
        Waktu: {gotong_royong["waktu"]}<br>
        Tempat: {gotong_royong["tempat"]}<br>
        Kegiatan: {gotong_royong["kegiatan"]}
    </div>
    """, unsafe_allow_html=True)

# Jadwal ronda
elif menu == "Jadwal Ronda":

    st.title("🌙 Jadwal Ronda Malam")
    st.info("Waktu ronda: 22.00-05.00 WIB")
    st.write("Setiap kelompok terdiri dari tiga orang.")

    for data in ronda:
        st.markdown(f"""
        <div class="kartu">
            <h3>{data[0]}</h3>
            <b>Petugas:</b> {data[1]}<br>
            <b>Tanggal bertugas:</b> {data[2]} Desember 2026
        </div>
        """, unsafe_allow_html=True)

    st.caption("Terima kasih kepada warga yang bertugas menjaga keamanan lingkungan.")

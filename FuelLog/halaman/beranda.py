import streamlit as st

st.title("Selamat Datang di FuelLog⛽")
st.write("Aplikasi untuk menghitung biaya dan konsumsi bensin kendaraan Anda.")

st.subheader("Mulai dari mana?")
st.markdown(
    """
1. **Konsumsi**: cari tahu berapa kilometer kendaraan Anda per liter bensin (km/L).
2. **Biaya**: perkirakan biaya bensin untuk perjalanan Anda, memakai angka km/L tadi.
3. **Catatan**: catat setiap kali mengisi bensin, supaya konsumsi asli kendaraan Anda terlihat.
4. **Bandingkan**: cek apakah Pertalite atau Pertamax yang lebih murah per kilometer.
"""
)
st.caption("Semua halaman juga bisa dibuka lewat menu di sebelah kiri.")

# Empat kotak menuju halaman, disusun dua kolom
kol1, kol2 = st.columns(2)

with kol1:
    with st.container(border=True):
        st.page_link("halaman/biaya.py", label="Biaya")
        st.caption("Berapa liter dan rupiah untuk satu perjalanan")
    with st.container(border=True):
        st.page_link("halaman/catatan.py", label="Catatan")
        st.caption("Catat setiap isi bensin dan lihat km/L-nya")

with kol2:
    with st.container(border=True):
        st.page_link("halaman/konsumsi.py", label="Konsumsi")
        st.caption("Kendaraan Anda irit atau boros")
    with st.container(border=True):
        st.page_link("halaman/bandingkan.py", label="Bandingkan")
        st.caption("Pertalite atau Pertamax, mana yang lebih murah per km")

st.caption(
    "Hasil perhitungan berupa perkiraan. Konsumsi sebenarnya berubah menurut kemacetan, "
    "muatan, dan cara berkendara."
)

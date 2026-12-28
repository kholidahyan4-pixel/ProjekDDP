import streamlit as st
from bantu import angka, isian

st.title("Konsumsi bensin")
st.caption(
    "Cari tahu kendaraan Anda irit atau boros, yaitu berapa kilometer yang ditempuh untuk satu liter bensin."
)

with st.expander("Cara mengukur km/L berapa"):
    st.markdown(
        """
**Langkah mengukur:**
1. Isi tangki sampai **penuh** (sampai pompa berhenti otomatis). Catat angka **odometer**.
2. Berkendara seperti biasa sampai bensin berkurang cukup banyak.
3. Isi tangki sampai **penuh** lagi. Catat odometer dan **jumlah liter** yang masuk.
4. **Jarak tempuh** = odometer sekarang dikurangi odometer awal. Masukkan jarak dan liter di bawah.

**Tips:** ukur beberapa kali lalu ambil rata-ratanya, karena hasil sekali ukur bisa berbeda-beda.
"""
    )


jarak = isian(
    "Jarak tempuh (km)", "kons_jarak", 380.0, min_value=0.0, step=10.0,
    help="Selisih odometer antara pengisian penuh yang pertama dan yang kedua.",
)
liter = isian(
    "Bensin terisi (liter)", "kons_liter", 31.5, min_value=0.0, step=0.5,
    help="Jumlah bensin yang masuk saat pengisian penuh yang kedua (lihat struk atau pompa).",
)

if st.button("Hitung"):
    if jarak <= 0 or liter <= 0:
        # Cek dulu supaya tidak terjadi pembagian dengan nol
        st.warning("Kedua kotak harus diisi dengan angka lebih dari nol.")
    else:
        km_per_liter = jarak / liter
        liter_per_100 = 100 * liter / jarak
        st.success(
            f"Konsumsi kendaraan Anda: {angka(km_per_liter, 1)} km/L "
            f"({angka(liter_per_100, 1)} liter per 100 km)."
        )
        st.write(
            "Makin besar angka km/L, makin irit. Angka ini bisa dipakai di halaman Biaya dan Bandingkan."
        )

st.page_link("halaman/catatan.py", label="Halaman berikutnya →")

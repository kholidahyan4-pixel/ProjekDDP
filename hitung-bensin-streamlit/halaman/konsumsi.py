import streamlit as st
from bantu import angka

st.title("Konsumsi bensin")

jarak = st.number_input("Jarak tempuh (km)", min_value=0.0, value=380.0, step=10.0)
liter = st.number_input("Bensin terisi (liter)", min_value=0.0, value=31.5, step=0.5)

if st.button("Hitung"):
    if jarak <= 0 or liter <= 0:
        # Cek dulu supaya tidak terjadi pembagian dengan nol
        st.warning("Isi kedua kotak dengan angka lebih dari nol.")
    else:
        km_per_liter = jarak / liter
        liter_per_100 = 100 * liter / jarak
        st.success(
            f"Konsumsi: {angka(km_per_liter, 1)} km/L "
            f"({angka(liter_per_100, 1)} liter per 100 km)"
        )

st.page_link("halaman/catatan.py", label="Halaman berikutnya →")

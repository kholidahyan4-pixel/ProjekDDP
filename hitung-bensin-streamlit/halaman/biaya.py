import streamlit as st
from bantu import angka

st.title("Biaya perjalanan")

# Kotak isian (menggantikan <input> di HTML)
jarak = st.number_input("Jarak sekali jalan (km)", min_value=0.0, value=120.0, step=10.0)
kmpl = st.number_input("Konsumsi kendaraan (km/L)", min_value=0.0, value=12.0, step=0.5)
harga = st.number_input("Harga bensin (Rp per liter)", min_value=0, value=10000, step=100)

# Tombol (menggantikan <button onclick="hitung()">)
if st.button("Hitung"):
    if jarak <= 0 or kmpl <= 0 or harga <= 0:
        st.warning("Isi ketiga kotak dengan angka lebih dari nol.")
    else:
        # HITUNG
        liter = jarak / kmpl
        biaya = liter * harga
        # TAMPILKAN
        st.success(f"Butuh {angka(liter, 1)} liter, biayanya Rp {angka(biaya, 0)}")

st.page_link("halaman/konsumsi.py", label="Halaman berikutnya →")

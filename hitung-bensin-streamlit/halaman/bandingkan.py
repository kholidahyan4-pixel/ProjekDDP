import streamlit as st
from bantu import angka

st.title("Pertalite atau Pertamax")

# Dua kolom berdampingan
kolom_p, kolom_x = st.columns(2)

with kolom_p:
    st.subheader("Pertalite")
    harga_p = st.number_input("Harga (Rp per liter)", min_value=0, value=10000, step=100, key="hp")
    kons_p = st.number_input("Konsumsi (km/L)", min_value=0.0, value=12.0, step=0.1, key="kp")

with kolom_x:
    st.subheader("Pertamax")
    harga_x = st.number_input("Harga (Rp per liter)", min_value=0, value=12200, step=100, key="hx")
    kons_x = st.number_input("Konsumsi (km/L)", min_value=0.0, value=12.6, step=0.1, key="kx")

if st.button("Bandingkan"):
    if harga_p <= 0 or kons_p <= 0 or harga_x <= 0 or kons_x <= 0:
        st.warning("Isi keempat kotak dengan angka lebih dari nol.")
    else:
        # HITUNG ongkos per km
        km_p = harga_p / kons_p
        km_x = harga_x / kons_x

        # TAMPILKAN
        st.write(f"Pertalite: Rp {angka(km_p, 0)} per km")
        st.write(f"Pertamax: Rp {angka(km_x, 0)} per km")

        # Pilih kesimpulan: tiga kemungkinan
        if km_p < km_x:
            st.success(f"Pertalite lebih murah. Hemat Rp {angka((km_x - km_p) * 100, 0)} tiap 100 km.")
        elif km_x < km_p:
            st.success(f"Pertamax lebih murah. Hemat Rp {angka((km_p - km_x) * 100, 0)} tiap 100 km.")
        else:
            st.info("Ongkos per km keduanya sama.")

st.page_link("halaman/biaya.py", label="← Kembali ke awal")

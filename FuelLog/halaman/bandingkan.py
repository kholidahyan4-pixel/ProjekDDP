import streamlit as st
from bantu import angka, isian

st.title("Pertalite atau Pertamax")
st.caption(
    "Bensin yang harganya lebih mahal belum tentu membuat ongkos per kilometer lebih mahal, "
    "karena mesin bisa lebih irit."
)

with st.expander("Cara membandingkan kedua bensin"):
    st.markdown(
        """
**Langkah:**
1. Isi **harga per liter** untuk tiap jenis bensin, sesuai harga di SPBU.
2. Isi **konsumsi** tiap jenis dalam km/L. Hasil terbaik didapat dari pengalaman Anda sendiri: isi satu tangki dengan jenis pertama, ukur di halaman **Konsumsi**, lalu ulangi dengan jenis kedua.
3. Tekan **Bandingkan**.

**Perlu diingat:** pilih jenis bensin yang sesuai anjuran pabrikan kendaraan Anda (lihat buku manual). Memakai bensin dengan oktan lebih rendah dari anjuran bisa merusak mesin. Perbandingan di sini hanya soal biaya per kilometer.
"""
    )

# Dua kolom berdampingan
kolom_p, kolom_x = st.columns(2)

with kolom_p:
    st.subheader("Pertalite")
    harga_p = isian(
        "Harga (Rp per liter)", "band_hp", 10000, min_value=0, step=100,
        help="Harga Pertalite per liter di SPBU.",
    )
    kons_p = isian(
        "Konsumsi (km/L)", "band_kp", 12.0, min_value=0.0, step=0.1,
        help="Kilometer per liter kendaraan Anda saat memakai Pertalite.",
    )

with kolom_x:
    st.subheader("Pertamax")
    harga_x = isian(
        "Harga (Rp per liter)", "band_hx", 12200, min_value=0, step=100,
        help="Harga Pertamax per liter di SPBU.",
    )
    kons_x = isian(
        "Konsumsi (km/L)", "band_kx", 12.6, min_value=0.0, step=0.1,
        help="Kilometer per liter kendaraan Anda saat memakai Pertamax.",
    )

if st.button("Bandingkan"):
    if harga_p <= 0 or kons_p <= 0 or harga_x <= 0 or kons_x <= 0:
        st.warning("Keempat kotak harus diisi dengan angka lebih dari nol.")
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

st.page_link("halaman/beranda.py", label="← Kembali ke beranda")

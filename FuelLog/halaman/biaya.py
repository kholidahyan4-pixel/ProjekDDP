import streamlit as st
from bantu import angka, isian

st.title("Biaya perjalanan")
st.caption("Perkirakan berapa liter bensin dan berapa rupiah yang dibutuhkan untuk satu perjalanan.")

with st.expander("Cara menggunakan nya"):
    st.markdown(
        """
**Langkah:**
1. Isi **jarak** perjalanan satu arah, dalam kilometer.
2. Isi **konsumsi kendaraan**, yaitu berapa kilometer yang bisa ditempuh dengan satu liter bensin. Belum tahu? Hitung dulu di halaman **Konsumsi**.
3. Isi **harga bensin** per liter sesuai harga di SPBU.
4. Tekan **Hitung**.

"""
    )

jarak = isian(
    "Jarak sekali jalan (km)", "biaya_jarak", 120.0, min_value=0.0, step=10.0,
    help="Jarak dari tempat berangkat ke tujuan, satu arah saja.",
)
kmpl = isian(
    "Konsumsi kendaraan (km/L)", "biaya_kmpl", 12.0, min_value=0.0, step=0.5,
    help="Kilometer yang ditempuh per satu liter bensin. Belum tahu? Hitung di halaman Konsumsi.",
)
harga = isian(
    "Harga bensin (Rp per liter)", "biaya_harga", 10000, min_value=0, step=100,
    help="Lihat harga di SPBU tempat Anda biasa mengisi.",
)

if st.button("Hitung"):
    if jarak <= 0 or kmpl <= 0 or harga <= 0:
        st.warning("Semua kotak harus diisi dengan angka lebih dari nol.")
    else:
        # HITUNG
        liter = jarak / kmpl
        biaya = liter * harga
        # TAMPILKAN
        st.success(
            f"Sekali jalan: butuh {angka(liter, 1)} liter bensin, biayanya Rp {angka(biaya, 0)}."
        )
        st.write(
            f"Kalau pulang-pergi: {angka(liter * 2, 1)} liter, biayanya Rp {angka(biaya * 2, 0)}."
        )

st.page_link("halaman/konsumsi.py", label="Halaman berikutnya →")

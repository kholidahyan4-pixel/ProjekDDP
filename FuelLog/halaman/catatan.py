import json
from pathlib import Path

import streamlit as st
from bantu import angka

# Data disimpan di file catatan.json (menggantikan localStorage di browser)
BERKAS = Path(__file__).resolve().parent.parent / "catatan.json"


def muat():
    """Baca daftar catatan dari file. Kalau belum ada, kembalikan daftar kosong."""
    if BERKAS.exists():
        return json.loads(BERKAS.read_text(encoding="utf-8"))
    return []


def simpan_ke_berkas(data):
    BERKAS.write_text(json.dumps(data), encoding="utf-8")


st.title("Catatan isi bensin")
st.caption(
    "Buku catatan isi bensin Anda. Dari selisih odometer, aplikasi menghitung konsumsi asli di setiap isian."
)

with st.expander("cara mengisi catatan"):
    st.markdown(
        """
**Kapan mencatat:** setiap kali Anda mengisi bensin sampai **penuh** (sampai pompa berhenti otomatis).

**Yang dicatat:**
1. **Odometer**: angka total kilometer di spidometer, dilihat saat mengisi.
2. **Liter**: jumlah bensin yang masuk (tertera di struk atau pompa).
3. **Total bayar**: jumlah rupiah di struk.

"""
    )

# Formulir: kotak isian dan tombol Simpan jadi satu kelompok
with st.form("form_catatan", clear_on_submit=True):
    odo = st.number_input(
        "Odometer (km)", min_value=0.0, value=0.0, step=1.0, format="%.0f",
        help="Angka total kilometer di spidometer saat Anda mengisi bensin.",
    )
    liter = st.number_input(
        "Liter", min_value=0.0, value=0.0, step=0.5,
        help="Jumlah bensin yang masuk, sesuai struk atau pompa.",
    )
    total = st.number_input(
        "Total bayar (Rp)", min_value=0, value=0, step=1000,
        help="Jumlah rupiah yang Anda bayar untuk pengisian ini.",
    )
    kirim = st.form_submit_button("Simpan")

if kirim:
    data = muat()
    if odo <= 0 or liter <= 0 or total <= 0:
        st.warning("Isi ketiga kotak dengan angka lebih dari nol.")
    elif data and odo <= data[-1]["odo"]:
        st.warning(
            f"Odometer harus lebih besar dari catatan sebelumnya ({angka(data[-1]['odo'], 0)})."
        )
    else:
        data.append({"odo": odo, "liter": liter, "total": total})
        simpan_ke_berkas(data)
        st.success("Tersimpan.")

if st.button("Hapus semua"):
    simpan_ke_berkas([])
    st.success("Semua catatan dihapus.")

# Tampilkan tabel (dibaca setelah simpan/hapus, supaya selalu yang terbaru)
data = muat()
if not data:
    st.info("Belum ada catatan. Isi formulir di atas setelah Anda mengisi bensin sampai penuh.")
else:
    baris = []
    for i, c in enumerate(data):
        kmpl = "-"  # isian pertama belum punya pembanding
        if i > 0:
            jarak = c["odo"] - data[i - 1]["odo"]
            kmpl = angka(jarak / c["liter"], 1)
        baris.append({
            "Odometer": angka(c["odo"], 0),
            "Liter": angka(c["liter"], 1),
            "Bayar": "Rp " + angka(c["total"], 0),
            "km/L": kmpl,
        })
    st.dataframe(baris, hide_index=True)
    st.caption("km/L = (odometer sekarang − odometer sebelumnya) ÷ liter. Makin besar, makin irit.")

st.page_link("halaman/bandingkan.py", label="Halaman berikutnya →")

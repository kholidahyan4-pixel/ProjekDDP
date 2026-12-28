import streamlit as st


def angka(nilai, desimal=1):
    """Ubah angka ke format Indonesia: 100000 -> '100.000', 12.06 -> '12,1'."""
    teks = f"{nilai:,.{desimal}f}"          # contoh: 100,000.0 (format Inggris)
    teks = teks.replace(",", "#")           # tukar tanda ribuan dan koma
    teks = teks.replace(".", ",")
    teks = teks.replace("#", ".")
    return teks


def isian(label, kunci, awal, **opsi):
    """Kotak isian angka yang nilainya TETAP ADA saat pindah halaman.

    Streamlit melupakan isi kotak kalau halamannya ditinggalkan. Karena itu nilainya
    disimpan di st.session_state dengan nama `kunci` (tempat penyimpanan yang tidak
    ikut terhapus), lalu dipasang kembali ke kotak setiap halaman dibuka.
    """
    if kunci not in st.session_state:
        st.session_state[kunci] = awal                      # nilai awal, hanya sekali

    st.session_state["_" + kunci] = st.session_state[kunci]  # pasang nilai tersimpan ke kotak

    def simpan():
        # Dipanggil otomatis saat isi kotak diubah: salin ke tempat penyimpanan
        st.session_state[kunci] = st.session_state["_" + kunci]

    return st.number_input(label, key="_" + kunci, on_change=simpan, **opsi)

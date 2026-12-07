import streamlit as st

# Pengaturan halaman (harus dipanggil paling awal)
st.set_page_config(page_title="Hitungan bensin")

# Daftar halaman. Menunya muncul otomatis di sebelah kiri (sidebar).
halaman = st.navigation([
    st.Page("halaman/biaya.py", title="Biaya", default=True),
    st.Page("halaman/konsumsi.py", title="Konsumsi"),
    st.Page("halaman/catatan.py", title="Catatan"),
    st.Page("halaman/bandingkan.py", title="Bandingkan"),
])

# Jalankan halaman yang sedang dipilih
halaman.run()

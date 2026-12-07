def angka(nilai, desimal=1):
    """Ubah angka ke format Indonesia: 100000 -> '100.000', 12.06 -> '12,1'."""
    teks = f"{nilai:,.{desimal}f}"          # contoh: 100,000.0 (format Inggris)
    teks = teks.replace(",", "#")           # tukar tanda ribuan dan koma
    teks = teks.replace(".", ",")
    teks = teks.replace("#", ".")
    return teks

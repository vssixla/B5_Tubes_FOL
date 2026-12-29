from pyswip import Prolog

prolog = Prolog()

# IMPLEMENTASI FACTS
# A. Faktor Material
prolog.assertz("kabel_komunikasi_rentan_terhadap_panas")  # F01
prolog.assertz("kabel_komunikasi_terpapar_api")  # F02
prolog.assertz("material_kemasan_mudah_terbakar")  # F03
prolog.assertz("pelindung_kabel_mengalami_kerusakan")  # F04
prolog.assertz("perangkat_komunikasi_terpapar_api")  # F05
prolog.assertz("konduktor_kabel_terputus")  # F06
prolog.assertz("perangkat_komunikasi_terpapar_asap")  # F07

# B. Faktor Perangkat
prolog.assertz("detektor_mengalami_kerusakan")  # F08
prolog.assertz("perangkat_komunikasi_membutuhkan_daya_listrik")  # F09
prolog.assertz("seluruh_pasokan_daya_perangkat_terhenti")  # F10
prolog.assertz("relay_komunikasi_mengalami_kerusakan")  # F11

# C. Faktor Lingkungan
prolog.assertz("instalasi_listrik_mengalami_korsleting")  # F12
prolog.assertz("asap_menyebar_ke_area_gudang")  # F13
prolog.assertz("panas_menyebar_ke_area_gudang")  # F14
prolog.assertz("kebakaran_bermula_di_ruang_listrik")  # F15
prolog.assertz("api_menyebar_ke_area_penyimpanan")  # F16

# D. Faktor Metode
prolog.assertz("jaringan_aktif_menggunakan_topologi_pohon")  # F17
prolog.assertz("jaringan_komunikasi_berpusat_pada_panel_pengendali")  # F18

# IMPLEMENTASI RULES
# R01 - Risiko kerusakan kabel komunikasi
prolog.assertz("kabel_komunikasi_berisiko_rusak :- "
    "kabel_komunikasi_rentan_terhadap_panas, " "kabel_komunikasi_terpapar_api")

# R02 - Risiko kebakaran material kemasan
prolog.assertz("material_kemasan_berisiko_terbakar :- "
    "material_kemasan_mudah_terbakar, " "api_menyebar_ke_area_penyimpanan")

# R03 - Risiko gangguan fungsi deteksi kebakaran
prolog.assertz("fungsi_deteksi_kebakaran_berisiko_terganggu :- "
    "detektor_mengalami_kerusakan")

# R04 - Pemutusan sambungan komunikasi
prolog.assertz("sambungan_komunikasi_terputus :- "
    "konduktor_kabel_terputus")

# R05 - Kehilangan fungsi komunikasi
prolog.assertz("perangkat_komunikasi_kehilangan_fungsi_komunikasi :- "
    "perangkat_komunikasi_membutuhkan_daya_listrik, " "seluruh_pasokan_daya_perangkat_terhenti")

# IMPLEMENTASI QUERY
print("============ PENGUJIAN FAKTA ============")
# Q01 - Pengujian fakta
hasil1 = list(prolog.query("kebakaran_bermula_di_ruang_listrik"))
print("Q01. Apakah kebakaran bermula di ruang listrik?", bool(hasil1))

# Q02 - Pengujian negasi fakta
hasil2 = list(prolog.query(r"\+ jaringan_aktif_menggunakan_topologi_pohon"))
print("Q02. Apakah jaringan aktif tidak menggunakan topologi pohon?", bool(hasil2))


print("\n============ PENGUJIAN RULES ============")
# Q03 - Implikasi dan konjungsi
hasil3 = list(prolog.query("kabel_komunikasi_berisiko_rusak"))
print("Q03. Apakah kabel komunikasi berisiko rusak?", bool(hasil3))

# Q04 - Implikasi
hasil4 = list(prolog.query("sambungan_komunikasi_terputus"))
print("Q04. Apakah sambungan komunikasi terputus?", bool(hasil4))

# Q05 - Implikasi dan konjungsi
hasil5 = list(prolog.query("perangkat_komunikasi_kehilangan_fungsi_komunikasi"))
print("Q05. Apakah perangkat komunikasi kehilangan fungsi komunikasi?", bool(hasil5))

# Q06 - Negasi kesimpulan
hasil6 = list(prolog.query(r"\+ fungsi_deteksi_kebakaran_berisiko_terganggu"))
print("Q06. Apakah risiko gangguan fungsi deteksi kebakaran tidak dapat dibuktikan?", bool(hasil6))
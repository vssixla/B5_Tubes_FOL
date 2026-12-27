from pyswip import Prolog
prolog = Prolog()

# IMPLEMENTASI FACTS
prolog.assertz("jaringan_aktif_menggunakan_topologi_pohon")     
prolog.assertz("kabel_komunikasi_rentan_terhadap_panas")
prolog.assertz("kabel_komunikasi_terpapar_api")
prolog.assertz("material_kemasan_mudah_terbakar")
prolog.assertz("detektor_mengalami_kerusakan")
prolog.assertz("instalasi_listrik_mengalami_korsleting")
prolog.assertz("asap_menyebar_ke_area_gudang")
prolog.assertz("panas_menyebar_ke_area_gudang")
prolog.assertz("api_muncul_di_ruang_listrik")
prolog.assertz("pelindung_kabel_mengalami_kerusakan")
prolog.assertz("perangkat_komunikasi_membutuhkan_daya_listrik")
prolog.assertz("api_menyebar_ke_area_penyimpanan")
prolog.assertz("api_mengenai_perangkat_komunikasi")
prolog.assertz("jaringan_komunikasi_berpusat_pada_panel_pengendali")
prolog.assertz("konduktor_kabel_terputus")
prolog.assertz("pasokan_daya_perangkat_terhenti")
prolog.assertz("pemeliharaan_perangkat_tidak_memadai")
prolog.assertz("relay_komunikasi_mengalami_kerusakan")
prolog.assertz("perangkat_komunikasi_terpapar_asap")
prolog.assertz("evaluasi_rute_alternatif_belum_optimal")
prolog.assertz("jalur_komunikasi_antarlantai_terganggu")

# IMPLEMENTASI RULES
prolog.assertz("kabel_komunikasi_berisiko_rusak :- kabel_komunikasi_rentan_terhadap_panas, kabel_komunikasi_terpapar_api")
prolog.assertz("material_kemasan_berisiko_terbakar :- material_kemasan_mudah_terbakar, api_menyebar_ke_area_penyimpanan")
prolog.assertz("fungsi_deteksi_kebakaran_berisiko_terganggu :- detektor_mengalami_kerusakan")
prolog.assertz("sambungan_komunikasi_terputus :- konduktor_kabel_terputus")
prolog.assertz("perangkat_komunikasi_kehilangan_fungsi_komunikasi :- perangkat_komunikasi_membutuhkan_daya_listrik, pasokan_daya_perangkat_terhenti")

# IMPLEMENTASI QUERY
print("============ PENGUJIAN FAKTA ============")
hasil1 = list(prolog.query("kabel_komunikasi_berisiko_rusak"))
print("Apakah kabel komunikasi berisiko rusak?", bool(hasil1))

hasil2 = list(prolog.query("api_muncul_di_ruang_listrik"))
print("Apakah api muncul di ruang listrik?", bool(hasil2))

# Fakta yang salah
hasil3 = list(prolog.query(r"\+ jaringan_aktif_menggunakan_topologi_pohon"))
print("Apakah jaringan aktif tidak menggunakan topologi pohon?", bool(hasil3))

print("\n============ PENGUJIAN RULES ============")
# Implikasi
hasil1 = list(prolog.query("sambungan_komunikasi_terputus"))
print("Apakah sambungan komunikasi terputus?", bool(hasil1))

# Konjungsi dan implikasi
hasil2 = list(prolog.query("perangkat_komunikasi_kehilangan_fungsi_komunikasi"))
print("Apakah perangkat komunikasi kehilangan fungsi komunikasi?", bool(hasil2))

# Pernyataan yang Salah
hasil3 = list(prolog.query(r"\+ fungsi_deteksi_kebakaran_berisiko_terganggu"))
print("Apakah risiko gangguan fungsi deteksi kebakaran tidak dapat dibuktikan?", bool(hasil3))
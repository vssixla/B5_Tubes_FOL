from pyswip import Prolog
prolog = Prolog()

# Fakta-fakta yang digunakan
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
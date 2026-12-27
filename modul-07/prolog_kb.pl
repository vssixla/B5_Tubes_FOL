from pyswip import Prolog

prolog = Prolog()

# FACTS BERBASIS PREDIKAT
prolog.assertz("rentan_terhadap(r03, panas)")
prolog.assertz("terpapar(r03, api)")
prolog.assertz("kondisi_perangkat(n02, rusak)")
prolog.assertz("kondisi_konduktor(r03, terputus)")
prolog.assertz("membutuhkan(n02, daya_listrik)")

# FACTS DENGAN STRUKTUR
prolog.assertz("perangkat(n01, jenis(panel_pengendali), lokasi(ruang_panel_alarm, 1))")
prolog.assertz("perangkat(n02, jenis(detektor_asap), lokasi(area_penerimaan, 1))")
prolog.assertz("jaringan(jaringan_komunikasi, jumlah_vertex(29), jumlah_edge_kandidat(52))")
prolog.assertz("jaringan_aktif(jaringan_komunikasi, jumlah_edge(28), panjang_meter(184.42))")
prolog.assertz("model_graf(jaringan_komunikasi, arah(tidak_berarah), bobot(panjang_kabel, meter))")


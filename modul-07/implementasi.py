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


# RULES INFERENSI RELASIONAL 
# RULES INFERENSI RELASIONAL

# Rule 1 - Risiko kerusakan kabel komunikasi
prolog.assertz("berisiko_rusak_akibat(X, Y) :- rentan_terhadap(X, panas), terpapar(X, Y), Y = api")
# Rule 2 - Identifikasi kebutuhan daya perangkat yang rusak
prolog.assertz("perangkat_rusak_membutuhkan(X, Y) :- kondisi_perangkat(X, rusak), membutuhkan(X, Y)")
# Rule 3 - Identifikasi perangkat pada lantai yang sama
prolog.assertz(r"perangkat_se_lantai(X, Y) :- perangkat(X, _, lokasi(_, L)), perangkat(Y, _, lokasi(_, L)), X \= Y")


# PENGUJIAN QUERY
print("========== PENGUJIAN RULES INFERENSI ==========")
# Query 1 - Risiko kerusakan kabel komunikasi
print("\nQuery 1: Kabel apa yang berisiko rusak dan akibat apa?")
hasil1 = list(prolog.query("berisiko_rusak_akibat(X, Y)"))
print("Hasil:", hasil1)
# Query 2 - Kebutuhan daya perangkat yang rusak
print("\nQuery 2: Perangkat rusak apa dan membutuhkan sumber daya apa?")
hasil2 = list(prolog.query("perangkat_rusak_membutuhkan(X, Y)"))
print("Hasil:", hasil2)
# Query 3 - Perangkat pada lantai yang sama
print("\nQuery 3: Perangkat apa saja yang berada pada lantai yang sama?")
hasil3 = list(prolog.query("perangkat_se_lantai(X, Y)"))
print("Hasil:", hasil3)
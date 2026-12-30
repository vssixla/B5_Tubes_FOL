% IMPLEMENTASI FACTS
% Fakta kondisi dan hubungan jaringan

kondisi_konduktor(r03, terputus). % F01
bagian_jaringan(r03, jaringan_aktif). % F02
bergantung_pada_jalur(n02, r03). % F03
pusat_jaringan(jaringan_aktif, n01). % F04
rentan_terhadap(r03, panas). % F05
terpapar(r03, api). % F06
membutuhkan(n02, daya_listrik). % F07
kondisi_pasokan_daya(n02, terhenti). % F08
kondisi_perangkat(n02, rusak). % F09
sifat_material(kemasan, mudah_terbakar). % F10
menyebar_ke(api, area_penyimpanan). % F11
topologi(jaringan_aktif, pohon). % F12

% Facts dengan struktur dari pemodelan Graf

perangkat(n01, jenis(panel_pengendali), lokasi(ruang_panel_alarm, 1)). % F13
perangkat(n02, jenis(detektor_asap), lokasi(area_penerimaan, 1)). % F14
jaringan(jaringan_komunikasi, jumlah_vertex(29), jumlah_edge_kandidat(52)). % F15
jaringan_aktif(jaringan_komunikasi, jumlah_edge(28), panjang_meter(184.42)). % F16
model_graf(jaringan_komunikasi, arah(tidak_berarah), bobot(panjang_kabel, meter)). % F17


% IMPLEMENTASI RULES

% Rule 1 - Pemutusan sambungan komunikasi
sambungan_terputus(K, J) :- kondisi_konduktor(K, terputus), bagian_jaringan(K, J).

% Rule 2 - Kehilangan akses menuju panel
akses_panel_terputus(X, J) :- sambungan_terputus(K, J), bergantung_pada_jalur(X, K).

% Rule 3 - Rekomendasi evaluasi komunikasi
perlu_evaluasi_komunikasi(X, P) :- akses_panel_terputus(X, J), pusat_jaringan(J, P).

% Rule 4 - Risiko kerusakan kabel
berisiko_rusak(K, api) :- rentan_terhadap(K, panas), terpapar(K, api).

% Rule 5 - Kehilangan fungsi komunikasi
fungsi_komunikasi(X, tidak_berfungsi) :- membutuhkan(X, daya_listrik), kondisi_pasokan_daya(X, terhenti).

% Rule 6 - Risiko gangguan fungsi deteksi kebakaran
risiko_fungsi_deteksi(X, terganggu) :- perangkat(X, jenis(detektor_asap), lokasi(_, _)), kondisi_perangkat(X, rusak).

% Rule 7 - Rekomendasi pemeriksaan pasokan daya
perlu_pemeriksaan_daya(X, D) :- fungsi_komunikasi(X, tidak_berfungsi), kondisi_pasokan_daya(X, terhenti), membutuhkan(X, D), D = daya_listrik.

% Rule 8 - Rekomendasi pemeriksaan kabel
perlu_pemeriksaan_kabel(K, J) :- berisiko_rusak(K, api), bagian_jaringan(K, J).

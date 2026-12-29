% IMPLEMENTASI FACTS

kondisi_konduktor(r03, terputus).
bagian_jaringan(r03, jaringan_aktif).
bergantung_pada_jalur(n02, r03).
pusat_jaringan(jaringan_aktif, n01).
rentan_terhadap(r03, panas).
terpapar(r03, api).
membutuhkan(n02, daya_listrik).
kondisi_pasokan_daya(n02, terhenti).


% IMPLEMENTASI RULES

% Rule 1
sambungan_terputus(K, J) :-
    kondisi_konduktor(K, terputus),
    bagian_jaringan(K, J).

% Rule 2
akses_panel_terputus(X, J) :-
    sambungan_terputus(K, J),
    bergantung_pada_jalur(X, K).

% Rule 3
perlu_evaluasi_komunikasi(X, P) :-
    akses_panel_terputus(X, J),
    pusat_jaringan(J, P).

% Rule 4
berisiko_rusak(K, api) :-
    rentan_terhadap(K, panas),
    terpapar(K, api).

% Rule 5
fungsi_komunikasi(X, tidak_berfungsi) :-
    membutuhkan(X, daya_listrik),
    kondisi_pasokan_daya(X, terhenti).
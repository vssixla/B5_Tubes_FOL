"""Penjelasan logis berdasarkan aturan final, bukan trace internal SWI-Prolog."""
# Daftar aturan dan fakta yang diperlukan pada setiap langkah.
CHAINS = {
    1: [1], 2: [1,2], 3: [1,2,3], 4: [4], 5: [5], 6: [6],
    7: [5,7], 8: [4,8], 9: [5], 10: [1,2],
}
# Semua subgoal diperiksa melalui Prolog pada skenario aktif.
STEPS = {
    1: ('R01', [('F01','kondisi_konduktor(r03, terputus)'), ('F02','bagian_jaringan(r03, jaringan_aktif)')], 'sambungan_terputus(r03, jaringan_aktif)'),
    2: ('R02', [('R01','sambungan_terputus(r03, jaringan_aktif)'), ('F03','bergantung_pada_jalur({x}, r03)')], 'akses_panel_terputus({x}, jaringan_aktif)'),
    3: ('R03', [('R02','akses_panel_terputus({x}, jaringan_aktif)'), ('F04','pusat_jaringan(jaringan_aktif, n01)')], 'perlu_evaluasi_komunikasi({x}, n01)'),
    4: ('R04', [('F05','rentan_terhadap(r03, panas)'), ('F06','terpapar(r03, api)')], 'berisiko_rusak(r03, api)'),
    5: ('R05', [('F07','membutuhkan({x}, daya_listrik)'), ('F08','kondisi_pasokan_daya({x}, terhenti)')], 'fungsi_komunikasi({x}, tidak_berfungsi)'),
    6: ('R06', [('F14','perangkat({x}, jenis(detektor_asap), lokasi(_, _))'), ('F09','kondisi_perangkat({x}, rusak)')], 'risiko_fungsi_deteksi({x}, terganggu)'),
    7: ('R07', [('R05','fungsi_komunikasi({x}, tidak_berfungsi)'), ('F08','kondisi_pasokan_daya({x}, terhenti)'), ('F07','membutuhkan({x}, daya_listrik)')], 'perlu_pemeriksaan_daya({x}, daya_listrik)'),
    8: ('R08', [('R04','berisiko_rusak(r03, api)'), ('F02','bagian_jaringan(r03, jaringan_aktif)')], 'perlu_pemeriksaan_kabel(r03, jaringan_aktif)'),
}


def explain(qnum, active, runner):
    """Evaluasi subgoal konkret dari model R03/N02/N01 yang telah disepakati."""
    x = 'n01' if qnum in (9,10) else 'n02'
    steps = []
    for n in CHAINS[qnum]:
        rule, premises, goal = STEPS[n]
        rows = [(src, q.format(x=x)) for src,q in premises]
        goal = goal.format(x=x)
        results = runner([q for _,q in rows]+[goal], active)
        steps.append((rule, [(src,q,r['status']) for (src,q),r in zip(rows,results)], goal, results[-1]['status']))
    return steps

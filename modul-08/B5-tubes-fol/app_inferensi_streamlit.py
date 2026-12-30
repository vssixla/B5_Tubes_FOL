"""FireLogic: antarmuka teks untuk KB Modul 8 dan materi pembuktian EAS."""
from pathlib import Path
import re
import streamlit as st
import yaml
from inference_engine import inventory, signature, run_many, FAULTS, KB
from uji_inferensi import inferensi_list
from proof_explanation import explain, CHAINS

st.set_page_config(page_title='FireLogic: Fire Alarm Network Inference System', layout='wide', initial_sidebar_state='expanded')
ROOT = Path(__file__).resolve().parent
facts, rules = inventory()
scenarios = yaml.safe_load((ROOT/'scenario.yaml').read_text(encoding='utf-8'))['scenarios']

# Warna pilihan kelompok. Tidak ada logo, ikon dekoratif, atau gambar.
st.markdown('''<style>
[data-testid="stSidebar"] {background:#013C58;}
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] span {color:#FFFFFF;}
[data-testid="stSidebar"] [data-baseweb="select"] * {color:#013C58;}
h1,h2,h3 {color:#00537A;}
.stButton > button {background:#FFBA42;color:#013C58;border:1px solid #F5A201;border-radius:5px;}
.stButton > button:hover {background:#FFD35B;color:#013C58;border-color:#00537A;}
[data-testid="stCodeBlock"] {border-left:3px solid #A8E8F9;}
</style>''', unsafe_allow_html=True)

# Satu skenario aktif per sesi. Hasil disimpan dengan ID skenario dan fakta aktif.
if 'scenario' not in st.session_state:
    st.session_state.scenario = 'S05'
if 'active' not in st.session_state:
    st.session_state.active = list(scenarios['S05']['active'])
if 'results' not in st.session_state:
    st.session_state.results = {}
if 'custom' not in st.session_state:
    st.session_state.custom = None
if 'proof' not in st.session_state:
    st.session_state.proof = None


def activate(sid, active):
    # Hapus hasil lama agar tidak tertukar dengan skenario yang baru.
    st.session_state.scenario = sid
    st.session_state.active = list(active)
    st.session_state.results = {}
    st.session_state.custom = None
    st.session_state.proof = None


def batch(queries):
    # Tidak menyimpan Prolog global; tiap batch dimuat dalam proses terpisah.
    try:
        return run_many(queries, st.session_state.active)
    except Exception as exc:
        return [{'status':'ERROR','error':str(exc),'bindings':[]} for _ in queries]


def result_view(result):
    # False adalah kegagalan pembuktian, bukan bukti negasi.
    status = result['status']
    if status == 'VALID':
        st.markdown('**VALID (True)**')
        st.write(f"Jumlah solusi: {len(result['bindings'])}")
        for b in result['bindings']:
            st.write(', '.join(f'{k} = {v}' for k,v in b.items()) or 'Kesimpulan terbukti.')
    elif status == 'TIDAK VALID':
        st.markdown('**TIDAK VALID (False)**')
        st.write('Kesimpulan tidak dapat dibuktikan berdasarkan KB aktif.')
    else:
        st.markdown('**ERROR**')
        st.write(result.get('error','Kesalahan eksekusi.'))


def run_ids(ids):
    # Jalankan query asli Tahap 2; tidak menggunakan hasil yang ditetapkan di UI.
    out = batch([inferensi_list[i-1]['query'] for i in ids])
    st.session_state.results.update(dict(zip(ids,out)))


def active_facts():
    return {k:v for k,v in facts.items() if k not in FAULTS or k in st.session_state.active}


# Rumus memakai simbol yang telah ditentukan dalam laporan Tahap 2.
FOL = {
'R01': r'\forall k\forall j((C(k,terputus)\land G(k,j))\to S(k,j))',
'R02': r'\forall x\forall k\forall j((S(k,j)\land D(x,k))\to A(x,j))',
'R03': r'\forall x\forall j\forall p((A(x,j)\land P(j,p))\to E(x,p))',
'R04': r'\forall k((V(k,panas)\land T(k,api))\to R(k,api))',
'R05': r'\forall x((M(x,daya\_listrik)\land L(x,terhenti))\to F(x,tidak\_berfungsi))',
'R06': r'\forall x\forall z\forall l((U(x,jenis(detektor\_asap),lokasi(z,l))\land H(x,rusak))\to I(x,terganggu))',
'R07': r'\forall x\forall d((F(x,tidak\_berfungsi)\land L(x,terhenti)\land M(x,d)\land d=daya\_listrik)\to W(x,d))',
'R08': r'\forall k\forall j((R(k,api)\land G(k,j))\to B(k,j))',
}
SYMBOLS = ['C','G','D','P','V','T','M','L','H','U','S','A','E','R','F','I','W','B']
NAMES = ['kondisi_konduktor','bagian_jaringan','bergantung_pada_jalur','pusat_jaringan','rentan_terhadap','terpapar','membutuhkan','kondisi_pasokan_daya','kondisi_perangkat','perangkat','sambungan_terputus','akses_panel_terputus','perlu_evaluasi_komunikasi','berisiko_rusak','fungsi_komunikasi','risiko_fungsi_deteksi','perlu_pemeriksaan_daya','perlu_pemeriksaan_kabel']
PAGES = ['Beranda','Knowledge Base','Pengujian Inferensi','Rantai Penalaran','Unifikasi','Resolusi','Simulasi Skenario','Rekomendasi','Evaluasi Model']
with st.sidebar:
    st.header('FireLogic')
    page = st.radio('Navigasi', PAGES)
    st.write('Skenario aktif: '+st.session_state.scenario)
    st.write(f'Fakta aktif: {len(active_facts())} dari {len(facts)}')

st.title('FireLogic: Fire Alarm Network Inference System')
st.caption('Analisis Gangguan Jaringan Komunikasi Sistem Deteksi dan Alarm Kebakaran pada Gudang | Kelompok B5')
st.write('Skenario aktif: '+st.session_state.scenario)

if page == 'Beranda':
    st.header('Latar belakang dan tujuan')
    st.write('Kasus kebakaran gudang di Kosambi, Tangerang, menjadi konteks isu. Model ini menggunakan asumsi simulasi untuk menilai gangguan jaringan komunikasi, bukan merekonstruksi kondisi lapangan.')
    st.write('Jaringan aktif hasil MST memiliki satu jalur antara pasangan perangkat. Sebelum pemulihan, gangguan kabel pada jalur yang diperlukan dapat memutus akses perangkat menuju panel.')
    st.write('Tujuan: menguji hubungan sebab-akibat, menunjukkan proses penalaran FOL, dan menghasilkan rekomendasi berdasarkan KB.')
    st.subheader("Diagram Fishbone")

    st.write(
        "Diagram fishbone digunakan untuk mengidentifikasi "
        "faktor penyebab gangguan jaringan komunikasi sistem "
        "deteksi dan alarm kebakaran pada gudang."
    )

    fishbone_path = Path(__file__).resolve().parent / "assets" / "fishbone.png"

    if fishbone_path.exists():
        st.image(str(fishbone_path), use_container_width=True)
        st.caption("Diagram Fishbone Gangguan Komunikasi Sistem Deteksi dan Alarm Kebakaran")
    else:
        st.warning("File diagram fishbone belum ditemukan.")

    st.caption(
        "Diagram merupakan hasil analisis awal. Pada pemodelan Graf final, "
        "bobot edge menggunakan panjang kabel dalam meter."
    )
    st.subheader('Ringkasan Knowledge Base')
    st.write(f'{len({signature(t) for t in facts.values()})} predikat dasar | {len(facts)} facts awal | {len(rules)} rules | {len(inferensi_list)} query')
    st.write('Rantai utama: R01 sambungan terputus, R02 akses panel terputus, R03 evaluasi komunikasi.')
    if st.button('Periksa pemuatan Knowledge Base'):
        result_view(batch(['pusat_jaringan(jaringan_aktif, n01)'])[0])
    st.subheader('Ringkasan aturan')
    for i,item in enumerate(inferensi_list[:len(rules)],1):
        st.write(f'R{i:02d} — {item["nama"]}')

elif page == 'Knowledge Base':
    st.header('Knowledge Base')
    tabs=st.tabs(['Predikat','Konstanta','Facts','Rules','Source code'])
    with tabs[0]:
        st.write('Predikat merepresentasikan hubungan atau kondisi objek; aritas dihitung dari argumen terluar.')
        st.table([{'Predikat':n,'Aritas':a} for n,a in sorted({signature(v) for v in facts.values()})])
    with tabs[1]:
        # Atom dan angka diambil dari term, dengan mengabaikan nama predikat/fungtor.
        terms=' '.join(facts.values())+' '+ ' '.join(rules.values())
        atoms=sorted(set(re.findall(r'\b[a-z][a-z_0-9]*\b(?!\s*\()',terms)))
        # Hilangkan kecocokan parsial nama predikat/fungtor dengan tokenisasi penuh.
        atoms=sorted({m.group() for m in re.finditer(r'\b[a-z][a-z_0-9]*\b',terms) if not terms[m.end():].lstrip().startswith('(')})
        st.write('Atom: '+', '.join(atoms))
        nums=sorted(set(re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?![\w.])',terms)),key=float)
        st.write('Konstanta numerik: '+', '.join(nums))
        st.write('Angka berasal dari data graf kondisi normal dan identitas lantai, bukan hasil inferensi gangguan.')
    with tabs[2]:
        st.table([{'ID':k,'Facts':v,'Status':'Aktif' if k in active_facts() else 'Tidak aktif'} for k,v in facts.items()])
        st.write('F02–F03 merupakan asumsi relasional skenario. F13–F17 berasal dari pemodelan graf. F16 menggambarkan MST kondisi normal.')
    with tabs[3]:
        st.table([{'Simbol':s,'Predikat':n} for s,n in zip(SYMBOLS,NAMES)])
        for k,v in rules.items():
            st.subheader(k)
            st.code(v,language='prolog'); st.latex(FOL[k])
    with tabs[4]:
        st.code(KB.read_text(encoding='utf-8'),language='prolog')

elif page == 'Pengujian Inferensi':
    st.header('Pengujian Inferensi')
    if st.button('Jalankan seluruh 10 query'):
        run_ids(range(1,11))
    for i,item in enumerate(inferensi_list,1):
        with st.expander(f'Q{i:02d} — {item["nama"]}',expanded=i in (3,) or i in st.session_state.results):
            st.write(item['deskripsi']); st.code(item['query'],language='prolog')
            if st.button(f'Uji Q{i:02d}',key=f'q{i}'):
                run_ids([i])
            if i in st.session_state.results:
                result_view(st.session_state.results[i])
    st.subheader('Query kustom')
    q=st.text_input('Masukkan satu predikat KB (baca-saja)',value='perlu_evaluasi_komunikasi(n02, n01)')
    if st.button('Jalankan query kustom'):
        st.session_state.custom=(q,batch([q])[0])
    if st.session_state.custom:
        query,result=st.session_state.custom
        st.code(query,language='prolog'); result_view(result)
    st.caption('Query kustom mendukung atom, angka, variabel dan struktur. Perintah perubahan KB, operator, dan gabungan query tidak diizinkan.')

elif page == 'Rantai Penalaran':
    st.header('Rantai Penalaran')
    i=st.selectbox('Pilih query',range(1,11),index=2,format_func=lambda x:f'Q{x:02d} — {inferensi_list[x-1]["nama"]}')
    st.write('Prolog menelusuri tujuan ke premis melalui backward chaining. Urutan berikut menyajikan pembuktian logis dari fakta menuju kesimpulan.')
    st.write('Urutan aturan: '+' → '.join(f'R{n:02d}' for n in CHAINS[i]))
    if st.button('Periksa tahapan pembuktian'):
        try:
            steps=explain(i,st.session_state.active,run_many)
            st.session_state.proof=(i,steps)
        except Exception as exc:
            st.write('ERROR: '+str(exc))
    if st.session_state.proof and st.session_state.proof[0]==i:
        steps=st.session_state.proof[1]
        n=st.slider('Tampilkan hingga langkah',1,len(steps),len(steps)) if len(steps)>1 else 1
        for idx,(rule,rows,goal,status) in enumerate(steps[:n],1):
            st.subheader(f'Langkah {idx} — {rule}')
            st.table([{'Dasar':src,'Premis':q,'Status':res} for src,q,res in rows])
            st.code(goal,language='prolog'); st.write('Status kesimpulan: '+status)
        st.caption('Subgoal diperiksa dengan Prolog. Ini penjelasan terstruktur pada model R03/N02/N01, bukan rekaman trace internal.')

elif page == 'Unifikasi':
    st.header('Unifikasi dan Most General Unifier')
    st.write('Contoh manual dua langkah untuk Q02 pada KB awal (S05). Variabel rule dibedakan agar tidak bertabrakan.')
    st.code('akses_panel_terputus(n02, jaringan_aktif)',language='prolog')
    st.table([
        {'Langkah':'1','Pencocokan':'A(n02,jaringan_aktif) dengan A(X,J)','MGU':'X = n02, J = jaringan_aktif'},
        {'Langkah':'2','Pencocokan':'S(K,jaringan_aktif) dengan S(K1,J1)','MGU':'K1 = K, J1 = jaringan_aktif'},
        {'Langkah':'3','Pencocokan':'C(K,terputus) dengan F01','MGU':'K = r03'},
        {'Langkah':'4','Pencocokan':'G(r03,jaringan_aktif) dengan F02','MGU':'Identitas (kosong)'},
        {'Langkah':'5','Pencocokan':'D(n02,r03) dengan F03','MGU':'Identitas (kosong)'},
    ])
    st.write('Substitusi gabungan: X = n02, J = J1 = jaringan_aktif, K = K1 = r03.')
    if st.button('Uji tujuan pada skenario aktif'):
        result_view(batch(['akses_panel_terputus(n02, jaringan_aktif)'])[0])

elif page == 'Resolusi':
    st.header('Resolusi melalui sangkalan')
    st.write('Contoh pembuktian manual Q02 pada KB awal (S05), menggunakan R01, R02, F01–F03. Berbeda dari rekaman eksekusi SLD Prolog.')
    st.latex(r'(P\land Q)\to R\equiv \neg P\lor\neg Q\lor R')
    clauses=[('C1',r'\neg C(k,terputus)\lor\neg G(k,j)\lor S(k,j)'),('C2',r'\neg S(k,j)\lor\neg D(x,k)\lor A(x,j)'),('C3',r'C(r03,terputus)'),('C4',r'G(r03,jaringan\_aktif)'),('C5',r'D(n02,r03)'),('C6',r'\neg A(n02,jaringan\_aktif)')]
    for label,formula in clauses:
        st.write(label); st.latex(formula)
    st.subheader('Langkah resolusi')
    st.table([
        {'Klausa':'C7','Induk':'C1, C3','Substitusi':'k = r03','Resolven':'¬G(r03,j) ∨ S(r03,j)'},
        {'Klausa':'C8','Induk':'C7, C4','Substitusi':'j = jaringan_aktif','Resolven':'S(r03,jaringan_aktif)'},
        {'Klausa':'C9','Induk':'C2, C8','Substitusi':'k = r03, j = jaringan_aktif','Resolven':'¬D(x,r03) ∨ A(x,jaringan_aktif)'},
        {'Klausa':'C10','Induk':'C9, C5','Substitusi':'x = n02','Resolven':'A(n02,jaringan_aktif)'},
        {'Klausa':'C11','Induk':'C10, C6','Substitusi':'Identitas','Resolven':'□'},
    ])
    st.write('Klausa kosong menunjukkan kontradiksi dengan negasi tujuan. Maka tujuan merupakan konsekuensi logis dari premis pada KB awal.')

elif page == 'Simulasi Skenario':
    st.header('Simulasi Skenario')
    sid=st.selectbox('Pilih skenario',list(scenarios),index=list(scenarios).index(st.session_state.scenario) if st.session_state.scenario in scenarios else 0,format_func=lambda s:s+' — '+scenarios[s]['name'])
    st.write(scenarios[sid]['note'])
    st.write('Fakta gangguan yang diaktifkan: '+(', '.join(scenarios[sid]['active']) or 'Tidak ada'))
    if st.button('Terapkan skenario'):
        activate(sid,scenarios[sid]['active']); st.rerun()
    if st.button('Kembalikan KB awal (S05)'):
        activate('S05',scenarios['S05']['active']); st.rerun()
    st.subheader('Kondisi kustom')
    selected=st.multiselect('Pilih fakta gangguan',sorted(FAULTS),default=st.session_state.active,format_func=lambda f:f+' — '+facts[f])
    if st.button('Terapkan kondisi kustom'):
        activate('KUSTOM',selected); st.rerun()
    if st.button('Uji seluruh query pada skenario aktif'):
        run_ids(range(1,11))
    if st.session_state.results:
        st.table([{'Query':f'Q{i:02d}','Status':v['status'],'Solusi':len(v['bindings'])} for i,v in sorted(st.session_state.results.items())])
    st.write('Fakta yang tidak aktif tidak dianggap terbukti salah. Semua hasil dihitung ulang oleh Prolog.')

elif page == 'Rekomendasi':
    st.header('Rekomendasi berdasarkan inferensi')
    if st.button('Evaluasi rekomendasi'):
        run_ids([3,7,8])
    messages={3:'Evaluasi konektivitas perangkat menuju panel dan kelayakan pengalihan jalur.',7:'Periksa sumber pasokan daya utama dan cadangan perangkat.',8:'Periksa kondisi fisik kabel dan pelindungnya sebelum menentukan tindakan.'}
    for i,msg in messages.items():
        st.subheader(f'Q{i:02d} — '+inferensi_list[i-1]['nama'])
        if i in st.session_state.results:
            result=st.session_state.results[i]; result_view(result)
            if result['status']=='VALID': st.write(msg)
        else: st.write('Belum diuji pada skenario aktif.')

elif page == 'Evaluasi Model':
    st.header('Evaluasi dan batasan model')
    st.write('Asumsi: R03 diperlukan N02 untuk mencapai N01 sebelum pemulihan. Ketergantungan ini merupakan asumsi skenario, bukan hasil verifikasi jalur graf.')
    st.write('Fakta paparan api tidak membuktikan kerusakan; risiko dan kerusakan dibedakan. Terhentinya pasokan daya berarti seluruh sumber termasuk cadangan terhenti.')
    st.write('False berarti tidak dapat dibuktikan dari KB, bukan bukti negasi. Model tidak memperhitungkan suhu, durasi paparan, perubahan waktu, atau semua kemungkinan jalur.')
    st.write('F15–F17 adalah data model graf normal. Aplikasi tidak menghitung ulang MST dan tidak terhubung dengan sensor nyata.')
    st.write('Aplikasi merupakan sarana pembelajaran inferensi, bukan sistem keselamatan kebakaran operasional.')

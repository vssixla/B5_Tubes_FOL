import streamlit as st
from pyswip import Prolog
from pathlib import Path

KB_FILE = Path(__file__).resolve().parent / "prolog_kb.pl"

st.set_page_config(layout="wide")

# Inisialisasi Prolog
if "prolog" not in st.session_state:
    try:
        prolog = Prolog()
        prolog.consult(str(KB_FILE))

        st.session_state.prolog = prolog
        st.session_state.kb_loaded = True

    except Exception as e:
        st.error(f"Gagal memuat Knowledge Base: {e}")
        st.stop()

prolog = st.session_state.prolog

# Daftar inferensi
inferensi_list = [
    {
        "nama": "Inferensi 1: Pemutusan Sambungan Komunikasi",
        "query": "sambungan_terputus(K, J)",
        "deskripsi": "Mengidentifikasi kabel yang mengalami pemutusan sambungan komunikasi."
    },
    {
        "nama": "Inferensi 2: Kehilangan Akses Menuju Panel",
        "query": "akses_panel_terputus(X, J)",
        "deskripsi": "Mengidentifikasi perangkat yang kehilangan akses menuju panel melalui rantai inferensi dua langkah."
    },
    {
        "nama": "Inferensi 3: Rekomendasi Evaluasi Komunikasi",
        "query": "perlu_evaluasi_komunikasi(X, P)",
        "deskripsi": "Mengidentifikasi perangkat yang memerlukan evaluasi komunikasi melalui rantai inferensi tiga langkah."
    },
    {
        "nama": "Inferensi 4: Risiko Kerusakan Kabel",
        "query": "berisiko_rusak(K, api)",
        "deskripsi": "Mengidentifikasi kabel yang berisiko rusak akibat paparan api."
    },
    {
        "nama": "Inferensi 5: Kehilangan Fungsi Komunikasi",
        "query": "fungsi_komunikasi(X, tidak_berfungsi)",
        "deskripsi": "Mengidentifikasi perangkat yang kehilangan fungsi komunikasi akibat terhentinya pasokan daya."
    }
]


def run_query(query):
    try:
        query = query.strip().removesuffix(".")
        results = list(prolog.query(query))

        if not results:
            return "TIDAK VALID / TIDAK DITEMUKAN (False)"

        if all(not item for item in results):
            return "VALID. Proposisi terbukti benar (True)."

        formatted_results = "; ".join(
            ", ".join(f"{k} = {v}" for k, v in item.items())
            for item in results
        )

        return f"VALID (True). Hasil: {formatted_results}"

    except Exception as e:
        return f"ERROR: {e}"


# Tampilan aplikasi
st.title("Analisis Inferensi Gangguan Komunikasi Alarm Kebakaran")
st.markdown(f"Status KB: **File `{KB_FILE.name}` berhasil dimuat.**")
st.markdown("---")

col_kb, col_query = st.columns([1, 2])

with col_kb:
    st.header("Knowledge Base (KB)")
    st.markdown("KB dimuat dari file eksternal `prolog_kb.pl`")

    st.subheader("Struktur Prolog (.pl)")

    try:
        kb_content = KB_FILE.read_text(encoding="utf-8")
        st.code(kb_content, language="prolog")

    except FileNotFoundError:
        st.warning("File Knowledge Base tidak ditemukan.")


with col_query:
    st.header("Uji Inferensi Rantai Penalaran (FOL)")
    st.info("Pilih salah satu dari lima inferensi.")

    for i, item in enumerate(inferensi_list):

        with st.expander(item["nama"]):

            st.markdown(f"**Tujuan:** {item['deskripsi']}")
            st.code(item["query"], language="prolog")

            if st.button(
                f"UJI INFERENSI {i+1}",
                key=f"btn_{i}"
            ):
                result = run_query(item["query"])

                if result.startswith("VALID"):
                    st.success(result)
                elif result.startswith("ERROR"):
                    st.error(result)
                else:
                    st.warning(result)

    st.markdown("---")
    st.subheader("Uji Query Kustom")

    custom_query = st.text_input(
        "Masukkan Query Prolog",
        placeholder="perlu_evaluasi_komunikasi(n02, n01)"
    )

    if st.button("JALANKAN QUERY KUSTOM"):
        if custom_query.strip():
            result = run_query(custom_query)

            if result.startswith("VALID"):
                st.success(result)
            elif result.startswith("ERROR"):
                st.error(result)
            else:
                st.warning(result)
        else:
            st.warning("Masukkan query terlebih dahulu.")
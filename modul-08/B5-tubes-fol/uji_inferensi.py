from pathlib import Path
from pyswip import Prolog

# Inisialisasi dan pemuatan Knowledge Base
KB_FILE = Path(__file__).resolve().parent / "prolog_kb.pl"

# Daftar query pengujian inferensi
inferensi_list = [
    {
        "nama": "Pemutusan Sambungan Komunikasi",
        "query": "sambungan_terputus(K, J)",
        "deskripsi": "Kabel mana yang mengalami pemutusan sambungan?"
    },
    {
        "nama": "Kehilangan Akses Menuju Panel",
        "query": "akses_panel_terputus(X, J)",
        "deskripsi": "Perangkat mana yang kehilangan akses menuju panel?"
    },
    {
        "nama": "Rekomendasi Evaluasi Komunikasi",
        "query": "perlu_evaluasi_komunikasi(X, P)",
        "deskripsi": "Perangkat mana yang memerlukan evaluasi komunikasi menuju panel?"
    },
    {
        "nama": "Risiko Kerusakan Kabel",
        "query": "berisiko_rusak(K, api)",
        "deskripsi": "Kabel mana yang berisiko rusak akibat paparan api?"
    },
    {
        "nama": "Kehilangan Fungsi Komunikasi",
        "query": "fungsi_komunikasi(X, tidak_berfungsi)",
        "deskripsi": "Perangkat mana yang kehilangan fungsi komunikasi akibat gangguan daya?"
    },
    {
        "nama": "Risiko Gangguan Fungsi Deteksi",
        "query": "risiko_fungsi_deteksi(X, terganggu)",
        "deskripsi": "Perangkat mana yang berisiko mengalami gangguan fungsi deteksi?"
    },
    {
        "nama": "Rekomendasi Pemeriksaan Pasokan Daya",
        "query": "perlu_pemeriksaan_daya(X, D)",
        "deskripsi": "Perangkat mana yang memerlukan pemeriksaan pasokan daya?"
    },
    {
        "nama": "Rekomendasi Pemeriksaan Kabel",
        "query": "perlu_pemeriksaan_kabel(K, J)",
        "deskripsi": "Kabel mana yang memerlukan pemeriksaan kondisi fisik?"
    },
    {
        "nama": "Pengujian Gangguan Fungsi Panel N01",
        "query": "fungsi_komunikasi(n01, tidak_berfungsi)",
        "deskripsi": "Apakah fungsi komunikasi panel N01 tidak berfungsi?"
    },
    {
        "nama": "Pengujian Kehilangan Akses Panel N01",
        "query": "akses_panel_terputus(n01, jaringan_aktif)",
        "deskripsi": "Apakah N01 memenuhi kondisi kehilangan akses menuju panel?"
    }
]


# Menjalankan query melalui PySwip
def run_query(prolog, query):
    query = query.strip().removesuffix(".").strip()
    return list(prolog.query(query))

# Memformat hasil pembuktian dan binding variabel
def format_hasil(results):
    if not results:
        return "TIDAK VALID (False) - Kesimpulan tidak dapat dibuktikan."

    if all(not item for item in results):
        return "VALID (True) - Kesimpulan terbukti."

    binding = "; ".join(
        ", ".join(f"{k} = {v}" for k, v in item.items())
        for item in results
    )

    return f"VALID (True) - {binding}"


# Pengujian seluruh query
if __name__ == "__main__":
    prolog = Prolog()
    prolog.consult("prolog_kb.pl")

    print("Knowledge Base berhasil dimuat.")
    print("========== PENGUJIAN INFERENSI FOL ==========")

    for i, item in enumerate(inferensi_list, start=1):
        print(f"\nQ{i:02d} - {item['nama']}")
        print(f"Tujuan: {item['deskripsi']}")
        print(f"Query: {item['query']}")

        try:
            results = run_query(prolog, item["query"])
            print(f"Hasil: {format_hasil(results)}")
        except Exception as e:
            print(f"ERROR: {e}")

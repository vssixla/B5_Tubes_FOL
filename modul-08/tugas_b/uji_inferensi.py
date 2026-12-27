from pathlib import Path
from pyswip import Prolog

KB_FILE = Path(__file__).resolve().parent / "prolog_kb.pl"

# Daftar lima inferensi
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
        "deskripsi": "Uji rantai inferensi tiga langkah."
    },
    {
        "nama": "Risiko Kerusakan Kabel",
        "query": "berisiko_rusak(K, api)",
        "deskripsi": "Kabel mana yang berisiko rusak akibat api?"
    },
    {
        "nama": "Kehilangan Fungsi Komunikasi",
        "query": "fungsi_komunikasi(X, tidak_berfungsi)",
        "deskripsi": "Perangkat mana yang kehilangan fungsi komunikasi?"
    }
]


def run_query(prolog, query):
    query = query.strip().removesuffix(".").strip()
    return list(prolog.query(query))


def format_hasil(results):
    if not results:
        return "TIDAK VALID / TIDAK DITEMUKAN (False)"

    if all(not item for item in results):
        return "VALID (True) - Kesimpulan terbukti."

    binding = "; ".join(
        ", ".join(f"{k} = {v}" for k, v in item.items())
        for item in results
    )

    return f"VALID (True) - {binding}"


if __name__ == "__main__":
    prolog = Prolog()
    prolog.consult(str(KB_FILE))

    print("Knowledge Base berhasil dimuat.")

    for i, item in enumerate(inferensi_list, start=1):
        print(f"\nInferensi {i}: {item['nama']}")
        print(f"Query: {item['query']}")

        results = run_query(prolog, item["query"])
        print(format_hasil(results))
from pyswip import Prolog
from pathlib import Path

prolog = Prolog()

# Memuat Knowledge Base dari Modul 8
KB_FILE = Path(__file__).resolve().parent / "prolog_kb.pl"
prolog.consult(str(KB_FILE))

print("===== ANALISIS RANTAI UNIFIKASI =====")

# Pengujian Rule 1
print("\nLangkah 1: Pemutusan Sambungan Komunikasi")
hasil1 = list(prolog.query("sambungan_terputus(K, J)"))
print("Hasil:", hasil1)

# Pengujian Rule 2
print("\nLangkah 2: Kehilangan Akses Menuju Panel")
hasil2 = list(prolog.query("akses_panel_terputus(X, J)"))
print("Hasil:", hasil2)

# Pengujian Goal
print("\n===== PENGUJIAN GOAL =====")
goal = "akses_panel_terputus(n02, jaringan_aktif)"
hasil3 = list(prolog.query(goal))

print("Goal:", goal)
print("Hasil:", bool(hasil3))
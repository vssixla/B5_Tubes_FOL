from pyswip import Prolog

prolog = Prolog()

# IMPLEMENTASI FACTS
# Fakta spesifik: Akun1 merupakan akun yang diidentifikasi
prolog.assertz("akun(akun1)")

# Fakta pendukung: Akun1 menyebarkan hoax
prolog.assertz("menyebarkan_hoax(akun1)")

# IMPLEMENTASI RULES
prolog.assertz("sulit_dilacak(X) :- anonim(X)") # Premis 1: Akun anonim sulit dilacak
prolog.assertz("anonim(X) :- menyebarkan_hoax(X)") # Premis 2: Akun yang menyebarkan hoax merupakan akun anonim
prolog.assertz("sulit_diberantas(X) :- sulit_dilacak(X)") # Premis 3: Akun yang sulit dilacak akan sulit diberantas

# IMPLEMENTASI QUERY
print("============ PENGUJIAN INFERENSI ============")
hasil = list(prolog.query("sulit_diberantas(akun1)"))
print("Apakah Akun1 sulit diberantas?", bool(hasil))

# PENGUJIAN TANPA FAKTA PENDUKUNG
print("\n============ PENGUJIAN BATASAN INFERENSI ============")

# Menghapus sementara fakta Akun1 menyebarkan hoax
prolog.retractall("menyebarkan_hoax(akun1)")
hasil = list(prolog.query("sulit_diberantas(akun1)"))
print("Apakah Akun1 sulit diberantas?", bool(hasil))

# Mengembalikan fakta awal
prolog.assertz("menyebarkan_hoax(akun1)")
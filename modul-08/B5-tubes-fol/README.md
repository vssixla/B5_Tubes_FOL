# FireLogic: Fire Alarm Network Inference System

FireLogic merupakan aplikasi berbasis web yang menggunakan Logika Orde Pertama (*First-Order Logic*) untuk menganalisis gangguan jaringan komunikasi sistem deteksi dan alarm kebakaran pada gudang. Aplikasi dikembangkan menggunakan Python, SWI-Prolog, PySwip, dan Streamlit sebagai bagian dari Tugas Besar Matematika Diskrit Lanjut.

## Latar Belakang

Sistem deteksi dan alarm kebakaran membutuhkan jaringan komunikasi yang menghubungkan perangkat deteksi dengan panel pengendali. Paparan api, panas, dan gangguan pasokan daya dapat memengaruhi fungsi perangkat serta menghambat pengiriman informasi menuju panel pengendali.

Pada tugas besar Teori Graf sebelumnya, jaringan komunikasi dimodelkan menggunakan *Minimum Spanning Tree* (MST) untuk memperoleh total panjang kabel minimum. Namun, penggunaan topologi pohon menyebabkan perangkat bergantung pada jalur komunikasi aktif. Apabila salah satu kabel terputus, perangkat yang bergantung pada jalur tersebut dapat kehilangan akses menuju panel sebelum dilakukan pemulihan jaringan.

Permasalahan tersebut selanjutnya dianalisis menggunakan Logika Orde Pertama untuk mengetahui hubungan antara kondisi gangguan, dampak terhadap perangkat, dan rekomendasi penanganan.

## Diagram Fishbone

![Diagram Fishbone](assets/fishbone.png)

Diagram fishbone digunakan untuk mengidentifikasi faktor penyebab gangguan komunikasi sistem deteksi dan alarm kebakaran. Faktor tersebut meliputi manusia, perangkat, material, metode, pengukuran, dan lingkungan.

Hasil identifikasi menjadi dasar penyusunan facts dan rules dalam Knowledge Base.

Catatan: Diagram fishbone merupakan hasil analisis awal. Pada pemodelan Teori Graf final, bobot edge menggunakan panjang kabel dalam satuan meter.

## Tujuan

- Memodelkan kondisi dan hubungan antarobjek menggunakan Logika Orde Pertama.
- Mengidentifikasi gangguan jaringan komunikasi melalui proses inferensi.
- Menjelaskan tahapan pembuktian berdasarkan fakta dan aturan.
- Menghasilkan rekomendasi penanganan berdasarkan kesimpulan yang berhasil dibuktikan.
- Menyajikan hasil inferensi melalui antarmuka web yang interaktif.

## Knowledge Base

Knowledge Base dikembangkan secara bertahap berdasarkan hasil pemodelan Modul 6, Modul 7, dan Modul 8.

| Komponen | Jumlah |
|---|---:|
| Predikat dasar | 16 |
| Facts awal | 17 |
| Rules | 8 |
| Query pengujian | 10 |
| Rantai inferensi utama | 3 langkah |
| Skenario simulasi | 6 |
| Rekomendasi penanganan | 3 |

Rantai inferensi utama terdiri atas pemutusan sambungan komunikasi, kehilangan akses perangkat menuju panel pengendali, dan rekomendasi evaluasi komunikasi.

## Fitur Aplikasi

| Halaman | Deskripsi |
|---|---|
| Beranda | Menampilkan latar belakang, diagram fishbone, tujuan, dan ringkasan Knowledge Base. |
| Knowledge Base | Menampilkan predikat, konstanta, facts, dan rules. |
| Pengujian Inferensi | Menjalankan sepuluh query pengujian dan query kustom. |
| Rantai Penalaran | Menjelaskan hubungan antara fakta dan aturan dalam proses pembuktian. |
| Unifikasi | Menampilkan proses pencocokan term dan substitusi variabel (MGU). |
| Resolusi | Menampilkan konversi CNF dan pembuktian resolusi hingga mencapai klausa kosong. |
| Simulasi Skenario | Menguji inferensi berdasarkan perubahan kondisi gangguan. |
| Rekomendasi | Menampilkan rekomendasi penanganan berdasarkan hasil inferensi. |
| Evaluasi Model | Menjelaskan asumsi dan keterbatasan pemodelan. |

## Teknologi yang Digunakan

- Python 3.11 atau 3.12
- SWI-Prolog
- PySwip
- Streamlit
- PyYAML

## Struktur Program

```text
FireLogic/
├── .streamlit/
│   └── config.toml
├── assets/
│   └── fishbone.png
├── app_inferensi_streamlit.py
├── inference_engine.py
├── proof_explanation.py
├── prolog_kb.pl
├── uji_inferensi.py
├── scenario.yaml
├── requirements.txt
├── README.md
└── .gitignore
```

| File | Keterangan |
|---|---|
| `app_inferensi_streamlit.py` | Antarmuka utama aplikasi. |
| `inference_engine.py` | Pengelolaan Knowledge Base dan proses inferensi. |
| `proof_explanation.py` | Penyajian tahapan penalaran. |
| `prolog_kb.pl` | Penyimpanan facts dan rules. |
| `uji_inferensi.py` | Pengujian inferensi melalui terminal. |
| `scenario.yaml` | Konfigurasi kondisi pada setiap skenario. |
| `requirements.txt` | Daftar dependensi Python. |
| `config.toml` | Konfigurasi tema aplikasi. |

## Instalasi dan Penggunaan

Aplikasi menggunakan Python dan SWI-Prolog sebagai lingkungan pengembangan. Tahapan instalasi dan penggunaan berikut dilakukan melalui terminal pada direktori aplikasi.

### 1. Membuat Virtual Environment

```powershell
python -m venv .venv
```

### 2. Instalasi Dependensi

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Pengujian Inferensi melalui Terminal

```powershell
.\.venv\Scripts\python.exe uji_inferensi.py
```

### 4. Menjalankan Aplikasi Streamlit

```powershell
.\.venv\Scripts\python.exe -m streamlit run app_inferensi_streamlit.py
```

Aplikasi dapat diakses melalui browser pada alamat:

http://localhost:8501

## Skenario Simulasi

| ID | Skenario | Kondisi yang Dimodelkan |
|---|---|---|
| S01 | Kondisi normal | Tidak terdapat fakta gangguan yang diaktifkan. |
| S02 | Paparan api | Kabel komunikasi terpapar api. |
| S03 | Pemutusan kabel | Konduktor kabel komunikasi terputus. |
| S04 | Gangguan pasokan daya | Seluruh pasokan daya perangkat terhenti. |
| S05 | Gangguan gabungan | Seluruh fakta gangguan awal diaktifkan. |
| S06 | Pemulihan konektivitas | Gangguan sambungan dinonaktifkan, sedangkan kondisi gangguan lainnya tetap tersedia. |

Konfigurasi skenario disimpan dalam file `scenario.yaml`. Perubahan skenario memengaruhi fakta yang digunakan dalam proses inferensi tanpa mengubah Knowledge Base awal.

## Hasil Pengujian Inferensi

Pada skenario gangguan gabungan (S05), hasil pengujian berdasarkan Knowledge Base adalah sebagai berikut.

| ID | Pengujian | Hasil |
|---|---|---|
| Q01 | Pemutusan sambungan komunikasi | True |
| Q02 | Kehilangan akses menuju panel | True |
| Q03 | Rekomendasi evaluasi komunikasi | True |
| Q04 | Risiko kerusakan kabel | True |
| Q05 | Kehilangan fungsi komunikasi | True |
| Q06 | Risiko gangguan fungsi deteksi kebakaran | True |
| Q07 | Rekomendasi pemeriksaan pasokan daya | True |
| Q08 | Rekomendasi pemeriksaan kabel | True |
| Q09 | Pengujian gangguan fungsi panel N01 | False |
| Q10 | Pengujian kehilangan akses panel N01 | False |

Hasil True menunjukkan bahwa kesimpulan berhasil dibuktikan berdasarkan fakta dan aturan yang tersedia. Hasil False menunjukkan bahwa kesimpulan tidak dapat dibuktikan, bukan berarti kondisi sebaliknya telah terbukti benar.

## Rekomendasi Penanganan

Berdasarkan hasil inferensi, Knowledge Base menghasilkan tiga rekomendasi utama:

1. Evaluasi konektivitas perangkat N02 menuju panel pengendali N01.
2. Pemeriksaan pasokan daya utama dan cadangan perangkat N02.
3. Pemeriksaan kondisi fisik kabel komunikasi R03.

Rekomendasi ditampilkan berdasarkan kesimpulan yang berhasil dibuktikan pada skenario aktif.

## Batasan Model

FireLogic merupakan aplikasi simulasi dan analisis logika berdasarkan Knowledge Base yang telah disusun. Kondisi gangguan direpresentasikan melalui fakta dan asumsi skenario, bukan melalui pemantauan perangkat secara langsung.

Hubungan ketergantungan perangkat N02 terhadap kabel R03 merupakan asumsi pemodelan sebelum dilakukan pemulihan jaringan.

Tahapan penalaran disajikan berdasarkan pemeriksaan fakta dan aturan pendukung, bukan rekaman proses internal Prolog. Analisis unifikasi dan resolusi merupakan pembuktian teoritis berdasarkan Knowledge Base.

Aplikasi ini tidak ditujukan sebagai pengganti sistem deteksi dan alarm kebakaran operasional.

## Anggota Kelompok B5

| No. Absen | Nama |
|---|---|
| 251524034 | Alfina Azizah Anggrhaeni |
| 251524035 | Alia Ardani |
| 251524060 | Nazwa Rizqika Azzahra |

**Program Studi D4 Teknik Informatika**  
**Politeknik Negeri Bandung**  
**Matematika Diskrit Lanjut**
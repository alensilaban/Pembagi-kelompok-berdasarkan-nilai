import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Pembagi Kelompok Adil", layout="centered")
st.title("🎓 Pembagi Kelompok Siswa Otomatis")
st.write("Membagi kelompok secara merata berdasarkan nilai siswa.")

# 1. Input Data Siswa
st.subheader("1. Masukkan Data Siswa")
st.caption("Format: Nama, Nilai (satu siswa per baris)")

contoh_data = """Budi, 95
Siti, 92
Andi, 88
Dewi, 85
Rizky, 78
Putri, 75
Fajar, 65
Rina, 60
Doni, 55
Lestari, 50"""

data_input = st.text_area("Daftar Siswa & Nilai:", value=contoh_data, height=200)
jumlah_kelompok = st.number_input("Jumlah Kelompok yang Diinginkan:", min_value=2, max_value=20, value=3)

# 2. Proses Pembagian Kelompok
if st.button("Acak & Bagi Kelompok"):
    # Parsing teks menjadi list
    siswa = []
    for baris in data_input.strip().split("\n"):
        if "," in baris:
            nama, nilai = baris.split(",", 1)
            try:
                siswa.append({"Nama": nama.strip(), "Nilai": float(nilai.strip())})
            except ValueError:
                st.error(f"Nilai tidak valid pada baris: {baris}")
                st.stop()

    if len(siswa) < jumlah_kelompok:
        st.warning("Jumlah siswa lebih sedikit daripada jumlah kelompok!")
    else:
        # Acak sedikit urutan bagi siswa yang nilainya sama persis agar variasi tetap acak
        random.shuffle(siswa)
        # Urutkan dari nilai tertinggi ke terendah
        siswa_urut = sorted(siswa, key=lambda x: x["Nilai"], reverse=True)

        # Inisialisasi wadah kelompok
        kelompok = [[] for _ in range(jumlah_kelompok)]

        # Algoritma Snake Draft (Zig-Zag) agar pintar & kurang pintar tercampur rata
        for i, s in enumerate(siswa_urut):
            putaran = i // jumlah_kelompok
            indeks = i % jumlah_kelompok
            if putaran % 2 == 1:
                indeks = jumlah_kelompok - 1 - indeks
            kelompok[indeks].append(s)

        # 3. Tampilkan Hasil
        st.subheader("2. Hasil Pembagian Kelompok")
        cols = st.columns(2)
        
        for idx, anggota in enumerate(kelompok):
            df_kelompok = pd.DataFrame(anggota)
            rata_rata = df_kelompok["Nilai"].mean()
            
            with cols[idx % 2]:
                st.markdown(f"### Kelompok {idx + 1}")
                st.caption(f"Rata-rata Nilai: **{rata_rata:.1f}**")
                st.dataframe(df_kelompok, hide_index=True, use_container_width=True)
    
import streamlit as st

st.title("Kalkulator Sederhana")

angka1 = st.number_input("Masukkan angka pertama", value=0.0)
angka2 = st.number_input("Masukkan angka kedua", value=0.0)

operasi = st.selectbox(
    "Pilih operasi",
    ["Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)"]
)

if operasi == "Tambah (+)":
    hasil = angka1 + angka2
elif operasi == "Kurang (-)":
    hasil = angka1 - angka2
elif operasi == "Kali (×)":
    hasil = angka1 * angka2
elif operasi == "Bagi (÷)":
    if angka2 != 0:
        hasil = angka1 / angka2
    else:
        hasil = "Error: Tidak bisa membagi dengan nol"

st.write("### Hasil:")
st.success(hasil)

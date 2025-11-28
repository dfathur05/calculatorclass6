import streamlit as st

st.title("🔢 Kalkulator Sederhana")

# Input angka
number1 = st.number_input("Masukkan Angka Pertama", value=0.0)
number2 = st.number_input("Masukkan Angka Kedua", value=0.0)

# Pilihan operasi
operation = st.selectbox("Pilih Operasi", ["Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)"])

# Tombol hitung
if st.button("Hitung"):
    if operation == "Tambah (+)":
        result = number1 + number2
    elif operation == "Kurang (-)":
        result = number1 - number2
    elif operation == "Kali (×)":
        result = number1 * number2
    elif operation == "Bagi (÷)":
        if number2 == 0:
            result = "Error: Tidak bisa bagi 0!"
        else:
            result = number1 / number2

    st.success(f"Hasil: {result}")

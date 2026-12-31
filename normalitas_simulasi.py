import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

st.title("Uji Normalitas Data (Shapiro-Wilk)")
st.write("Upload file CSV untuk mengecek apakah data angka berdistribusi normal atau tidak.")

file = st.file_uploader("Upload file CSV", type=["csv"])

if file is not None:
    df = pd.read_csv(file)
    st.write("Preview data:")
    st.dataframe(df.head())

    kolom_angka = df.select_dtypes(include=np.number).columns

    if len(kolom_angka) == 0:
        st.warning("Tidak ada kolom angka di file ini.")
    else:
        kol = st.selectbox("Pilih kolom yang mau diuji", kolom_angka)
        data = df[kol].dropna()

        # Uji Shapiro-Wilk
        stat, p = stats.shapiro(data)

        st.subheader("Hasil Uji")
        st.write("Jumlah data (n):", len(data))
        st.write("Nilai Statistik (W):", round(stat, 4))
        st.write("p-value:", round(p, 4))

        if p > 0.05:
            st.success("Data berdistribusi normal (p > 0.05). Bisa lanjut pakai uji parametrik (misal: t-test).")
        else:
            st.error("Data tidak berdistribusi normal (p <= 0.05). Sebaiknya pakai uji non-parametrik (misal: Mann-Whitney).")

        # Visualisasi histogram
        st.subheader("Grafik Distribusi")
        fig, ax = plt.subplots()
        ax.hist(data, bins=15, edgecolor="black")
        ax.set_xlabel(kol)
        ax.set_ylabel("Frekuensi")
        ax.set_title(f"Histogram {kol}")
        st.pyplot(fig)
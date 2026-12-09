#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""Page 2: Data dan grafik harga satu aset."""
import pandas as pd
import requests
import streamlit as st
import yfinance as yf

NAVY, BIRU, BRICK, CREAM = "#14213D", "#5B6FAE", "#A8432F", "#FFFBF0"
INDEKS = {"IHSG": "^JKSE", "S&P 500": "^GSPC", "Nikkei 225": "^N225", "Hang Seng": "^HSI"}
KRIPTO = {"BTC": "bitcoin", "ETH": "ethereum", "SOL": "solana", "BNB": "binancecoin"}


@st.cache_data(ttl=60)
def riwayat(nama, hari=30):
    """Harga harian satu aset. Kolom: tanggal, harga. Indeks dari yfinance, kripto dari CoinGecko (US$)."""
    try:
        if nama in INDEKS:
            df = yf.Ticker(INDEKS[nama]).history(period=f"{hari + 10}d")
            df = df["Close"].dropna().tail(hari).reset_index()
            df.columns = ["tanggal", "harga"]
            df["tanggal"] = pd.to_datetime(df["tanggal"]).dt.tz_localize(None)
            return df
        url = f"https://api.coingecko.com/api/v3/coins/{KRIPTO[nama]}/market_chart"
        r = requests.get(url, params={"vs_currency": "usd", "days": hari, "interval": "daily"}, timeout=15)
        r.raise_for_status()
        df = pd.DataFrame(r.json()["prices"], columns=["tanggal", "harga"])
        df["tanggal"] = pd.to_datetime(df["tanggal"], unit="ms")
        return df
    except Exception:
        return pd.DataFrame(columns=["tanggal", "harga"])


def format_harga(nama, nilai):
    teks = f"{nilai:,.0f}" if nilai >= 100 else f"{nilai:,.2f}"
    teks = teks.replace(",", "X").replace(".", ",").replace("X", ".")
    return teks if nama in INDEKS else f"US$ {teks}"


def persen(x):
    return f"{x:+.2f}%".replace(".", ",")


# ---------- Tampilan ----------
st.title("Data dan grafik harga")

kiri, tengah, kanan = st.columns(3)
kelompok = kiri.radio("Kelompok", ["Indeks", "Kripto"], horizontal=True)
aset = tengah.selectbox("Aset", list(INDEKS) if kelompok == "Indeks" else list(KRIPTO))
hari = kanan.select_slider("Periode (hari)", options=[7, 14, 30, 60, 90], value=30)

df = riwayat(aset, hari)
if df.empty:
    st.warning("Data belum bisa diambil. Cek koneksi internet, lalu muat ulang.")
    st.stop()

# Kartu ringkas
awal, akhir = df["harga"].iloc[0], df["harga"].iloc[-1]
c1, c2, c3 = st.columns(3)
c1.metric("Harga terakhir", format_harga(aset, akhir))
c2.metric(f"Perubahan {hari} hari", persen((akhir / awal - 1) * 100))
c3.metric("Tertinggi", format_harga(aset, df["harga"].max()))

# Grafik garis
import plotly.graph_objects as go

fig = go.Figure()
fig.add_scatter(x=df["tanggal"], y=df["harga"], mode="lines", fill="tozeroy",
                line=dict(color=NAVY, width=3), fillcolor="rgba(20,33,61,0.10)")
fig.update_layout(height=360, margin=dict(l=0, r=0, t=10, b=0), plot_bgcolor=CREAM,
                  paper_bgcolor="rgba(0,0,0,0)", showlegend=False)
fig.update_yaxes(range=[df["harga"].min() * 0.98, df["harga"].max() * 1.02])
st.plotly_chart(fig)

# Tabel data
with st.expander("Lihat tabel data"):
    tabel = df.assign(tanggal=df["tanggal"].dt.strftime("%d %b %Y")).rename(
        columns={"tanggal": "Tanggal", "harga": "Harga"})
    st.dataframe(tabel, hide_index=True)
    st.download_button("Unduh CSV", tabel.to_csv(index=False).encode("utf-8"), f"{aset}.csv", "text/csv")

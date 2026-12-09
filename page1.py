#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:33
# Distributed under terms of the MIT license.

"""

"""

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

st.title("Pasar hari ini")
st.caption("Indeks saham dan kripto. Data di-cache 60 detik.")

if st.button("Muat ulang data"):
    st.cache_data.clear()
    st.rerun()

for kolom, nama in zip(st.columns(4), ["IHSG", "S&P 500", "BTC", "ETH"]):
    df = riwayat(nama, 7)
    with kolom, st.container(border=True):
        if len(df) < 2:
            st.metric(nama, "-", "data belum tersedia")
        else:
            akhir, awal = df["harga"].iloc[-1], df["harga"].iloc[-2]
            st.metric(nama, format_harga(nama, akhir), persen((akhir / awal - 1) * 100))


st.subheader("IHSG dan Bitcoin, 30 hari terakhir")
st.caption("Indeks awal = 100, supaya dua aset beda skala bisa dibandingkan.")
a, b = riwayat("IHSG", 30), riwayat("BTC", 30)
if a.empty or b.empty:
    st.warning("Data belum bisa diambil. Cek koneksi internet, lalu muat ulang.")
else:
    import plotly.graph_objects as go

    fig = go.Figure()
    for nama, df, warna in [("IHSG", a, NAVY), ("BTC", b, BIRU)]:
        fig.add_scatter(x=df["tanggal"], y=df["harga"] / df["harga"].iloc[0] * 100,
                        name=nama, mode="lines", line=dict(color=warna, width=3))
    fig.update_layout(height=360, margin=dict(l=0, r=0, t=10, b=0), plot_bgcolor=CREAM,
                      paper_bgcolor="rgba(0,0,0,0)", legend=dict(orientation="h", y=1.1),
                      yaxis_title="Indeks (awal = 100)")
    st.plotly_chart(fig)

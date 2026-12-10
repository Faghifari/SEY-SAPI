
#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:36
# Distributed under terms of the MIT license.

"""Page 3: Market Performance Comparison."""

import pandas as pd
import requests
import streamlit as st
import yfinance as yf

NAVY, BIRU, BRICK, CREAM = "#344054", "#C76F91", "#A8432F", "#FFFBF0"

INDEKS = {
    "IHSG": "^JKSE",
    "S&P 500": "^GSPC",
    "Nikkei 225": "^N225",
    "Hang Seng": "^HSI"
}

KRIPTO = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "SOL": "solana",
    "BNB": "binancecoin"
}


@st.cache_data(ttl=60)
def riwayat(nama, hari=30):
    """Harga harian satu aset. Kolom: tanggal, harga.
    Indeks dari yfinance, kripto dari CoinGecko (US$).
    """
    try:
        if nama in INDEKS:
            df = yf.Ticker(INDEKS[nama]).history(
                period=f"{hari + 10}d"
            )
            df = df["Close"].dropna().tail(hari).reset_index()
            df.columns = ["tanggal", "harga"]
            df["tanggal"] = pd.to_datetime(
                df["tanggal"]
            ).dt.tz_localize(None)
            return df

        url = (
            f"https://api.coingecko.com/api/v3/"
            f"coins/{KRIPTO[nama]}/market_chart"
        )

        r = requests.get(
            url,
            params={
                "vs_currency": "usd",
                "days": hari,
                "interval": "daily"
            },
            timeout=15
        )

        r.raise_for_status()

        df = pd.DataFrame(
            r.json()["prices"],
            columns=["tanggal", "harga"]
        )

        df["tanggal"] = pd.to_datetime(
            df["tanggal"], unit="ms"
        )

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

st.title("Market Performance Comparison")

st.markdown(
    """
    <p style="color:#344054;">
    Compare the performance of stock indices and cryptocurrencies
    across different periods.
    </p>
    """,
    unsafe_allow_html=True
)

# CSS chip dan warna teks
st.markdown(
    """
    <style>
    h1, h2, h3, p, label {
        color: #344054 !important;
    }

    .stMultiSelect [data-baseweb="tag"] {
        background-color: #344054 !important;
        color: #FFFFFF !important;
        border: 1px solid #344054 !important;
    }

    .stMultiSelect [data-baseweb="tag"] span {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }

    .stMultiSelect [data-baseweb="tag"] svg {
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

hari = st.select_slider(
    "Periode (hari)",
    options=[7, 14, 30, 60, 90],
    value=7
)

pilih_indeks = st.multiselect(
    "Indeks",
    list(INDEKS),
    default=list(INDEKS)
)

pilih_kripto = st.multiselect(
    "Kripto",
    list(KRIPTO),
    default=list(KRIPTO)
)

baris = []

for nama, kel in (
    [(n, "Indeks") for n in pilih_indeks]
    + [(n, "Kripto") for n in pilih_kripto]
):
    df = riwayat(nama, hari)

    if len(df) >= 2:
        baris.append({
            "aset": nama,
            "kelompok": kel,
            "return": (
                df["harga"].iloc[-1]
                / df["harga"].iloc[0] - 1
            ) * 100
        })

hasil = pd.DataFrame(baris)

if hasil.empty:
    st.info("Pilih minimal satu aset, atau cek koneksi internet.")
    st.stop()


# ---------- Grafik Batang ----------

import plotly.graph_objects as go

warna = [
    BRICK if r < 0 else (NAVY if k == "Indeks" else BIRU)
    for r, k in zip(hasil["return"], hasil["kelompok"])
]

fig = go.Figure(
    go.Bar(
        x=hasil["aset"],
        y=hasil["return"],
        marker_color=warna,
        text=[persen(r) for r in hasil["return"]],
        textposition="outside",
        textfont=dict(color=NAVY)
    )
)

fig.update_layout(
    height=380,
    margin=dict(l=0, r=0, t=20, b=0),
    plot_bgcolor=CREAM,
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color=NAVY),
    yaxis=dict(
        title=f"Perubahan {hari} hari (%)",
        color=NAVY,
        gridcolor="#E5DDCE",
        zerolinecolor="#D9CFB4"
    ),
    xaxis=dict(
        color=NAVY
    ),
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Dark Slate = indeks, Dusty Pink = kripto, "
    "Merah bata = penurunan."
)


# ---------- Ringkasan ----------

rata = hasil.groupby("kelompok")["return"].mean()

k1, k2, k3 = st.columns(3)

k1.metric(
    "Rata-rata kripto",
    persen(rata["Kripto"]) if "Kripto" in rata else "-"
)

k2.metric(
    "Rata-rata indeks",
    persen(rata["Indeks"]) if "Indeks" in rata else "-"
)

terburuk = hasil.loc[hasil["return"].idxmin()]

k3.metric(
    "Turun terdalam",
    terburuk["aset"],
    persen(terburuk["return"])
)

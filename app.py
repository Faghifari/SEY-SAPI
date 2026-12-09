#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:29
# Distributed under terms of the MIT license.

"""
Template source code tugas kelompok ELA6105
"""
import streamlit as st

st.set_page_config(page_title="Indeks & Kripto", page_icon="📈", layout="wide")

# ---------- Warna navy dan cream (berlaku untuk semua halaman) ----------
NAVY = "#14213D"
CREAM = "#F6EFDD"
KARTU = "#FFFBF0"

st.markdown(
    f"""
    <style>
    .stApp, [data-testid="stAppViewContainer"] {{ background-color: {CREAM}; color: {NAVY}; }}
    [data-testid="stHeader"] {{ background-color: {NAVY}; }}
    [data-testid="stHeader"] * {{ color: {CREAM} !important; }}
    h1, h2, h3, h4, p, label, span, li, small {{ color: {NAVY}; }}
    [data-testid="stVerticalBlockBorderWrapper"] {{ background-color: {KARTU}; border-color: #D9CFB4; border-radius: 14px; }}
    [data-testid="stMetric"] {{ background-color: transparent; }}
    .stButton > button, .stDownloadButton > button {{ background-color: {NAVY}; color: {CREAM}; border: none; border-radius: 10px; }}
    .stButton > button:hover, .stDownloadButton > button:hover {{ background-color: #2B3A67; color: {CREAM}; }}
    [data-testid="stExpander"] {{ background-color: {KARTU}; border-radius: 12px; }}
    </style>
    """,
    unsafe_allow_html=True,
)

pages = [
    st.Page("page1.py", title="Beranda", icon="🏠"),
    st.Page("page2.py", title="Data & grafik", icon="📊"),
    st.Page("page3.py", title="Bandingkan", icon="⚖️"),
    st.Page("page4.py", title="Profil anggota", icon="👤"),
]

try:
    pg = st.navigation(pages, position="top")  # menu di atas (Streamlit baru)
except TypeError:
    pg = st.navigation(pages)  # Streamlit lama: menu di samping

pg.run()

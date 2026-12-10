
#!/usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Distributed under terms of the MIT license.

"""
Template source code tugas kelompok ELA6105
Indeks & Kripto
"""

import streamlit as st

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Indeks & Kripto",
    page_icon="📈",
    layout="wide"
)

# ==========================================
# 2. COLOR PALETTE
# ==========================================

ROSE_PINK = "#C76F91"
CREAM = "#F6EFDD"
KARTU = "#FFFBF0"

DARK_SLATE = "#344054"
WHITE = "#FFFFFF"
BORDER = "#D9CFB4"

# ==========================================
# 3. GLOBAL CSS
# ==========================================

st.markdown(
    f"""
    <style>

    /* ==============================
       BACKGROUND & GENERAL TEXT
    ============================== */

    .stApp,
    [data-testid="stAppViewContainer"] {{
        background-color: {CREAM};
        color: {DARK_SLATE};
    }}

    /* Main text */
    h1, h2, h3, h4, h5, h6,
    p, li, label, small,
    [data-testid="stMarkdownContainer"] {{
        color: {DARK_SLATE};
    }}

    /* ==============================
       HEADER
    ============================== */

    [data-testid="stHeader"] {{
        background-color: {ROSE_PINK};
    }}

    [data-testid="stHeader"] * {{
        color: {CREAM} !important;
    }}

    /* Top navigation */
    [data-testid="stTopNav"],
    [data-testid="stNavigation"] {{
        background-color: {ROSE_PINK};
    }}

    [data-testid="stNavigation"] * {{
        color: {CREAM};
    }}

    /* ==============================
       TITLE
    ============================== */

    h1, h2, h3 {{
        color: {DARK_SLATE} !important;
        font-weight: 700;
    }}

    /* ==============================
       CARDS
    ============================== */

    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {KARTU};
        border: 1px solid {BORDER};
        border-radius: 14px;
    }}

    [data-testid="stMetric"] {{
        background-color: transparent;
    }}

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"],
    [data-testid="stMetricDelta"] {{
        color: {DARK_SLATE} !important;
    }}

    /* ==============================
       BUTTONS
    ============================== */

    .stButton > button,
    .stDownloadButton > button {{
        background-color: {ROSE_PINK};
        color: {WHITE} !important;
        border: none;
        border-radius: 10px;
        font-weight: 600;
    }}

    .stButton > button:hover,
    .stDownloadButton > button:hover {{
        background-color: {DARK_SLATE};
        color: {WHITE} !important;
        border: 1px solid {DARK_SLATE};
    }}

    /* ==============================
       INPUT & SELECT BOX
    ============================== */

    [data-baseweb="select"] > div {{
        background-color: {WHITE};
        border-color: {BORDER};
        color: {DARK_SLATE};
    }}

    [data-baseweb="input"] input {{
        color: {DARK_SLATE} !important;
    }}

    [data-baseweb="select"] input {{
        color: {DARK_SLATE} !important;
    }}

    /* ==============================
       MULTISELECT CHIPS
    ============================== */

    .stMultiSelect [data-baseweb="tag"] {{
        background-color: {DARK_SLATE} !important;
        color: {WHITE} !important;
        border: 1px solid {DARK_SLATE} !important;
        border-radius: 7px !important;
    }}

    .stMultiSelect [data-baseweb="tag"] span {{
        color: {WHITE} !important;
        font-weight: 600 !important;
    }}

    .stMultiSelect [data-baseweb="tag"] svg {{
        fill: {WHITE} !important;
        color: {WHITE} !important;
    }}

    .stMultiSelect [data-baseweb="tag"] path {{
        fill: {WHITE} !important;
    }}

    /* Multiselect dropdown */
    [data-baseweb="popover"] {{
        color: {DARK_SLATE};
    }}

    /* ==============================
       RADIO BUTTON & CHECKBOX
    ============================== */

    [data-testid="stRadio"] label,
    [data-testid="stCheckbox"] label {{
        color: {DARK_SLATE} !important;
    }}

    /* ==============================
       SLIDER
    ============================== */

    [data-testid="stSlider"] {{
        color: {ROSE_PINK};
    }}

    /* ==============================
       EXPANDER
    ============================== */

    [data-testid="stExpander"] {{
        background-color: {KARTU};
        border: 1px solid {BORDER};
        border-radius: 12px;
    }}

    [data-testid="stExpander"] summary {{
        color: {DARK_SLATE};
    }}

    /* ==============================
       DATAFRAME
    ============================== */

    [data-testid="stDataFrame"] {{
        border: 1px solid {BORDER};
        border-radius: 10px;
    }}

    /* ==============================
       LINKS
    ============================== */

    a {{
        color: {DARK_SLATE} !important;
    }}

    /* ==============================
       DIVIDER
    ============================== */

    hr {{
        border-color: {BORDER};
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================
# 4. NAVIGATION
# ==========================================

pages = [
    st.Page(
        "page1.py",
        title="Home",
        icon="🏠"
    ),

    st.Page(
        "page2.py",
        title="Data & Charts",
        icon="📊"
    ),

    st.Page(
        "page3.py",
        title="Data Comparison",
        icon="⚖️"
    ),

    st.Page(
        "page4.py",
        title="Member Profile",
        icon="👤"
    ),
]

# ==========================================
# 5. RUN APPLICATION
# ==========================================

try:
    pg = st.navigation(
        pages,
        position="top"
    )

except TypeError:
    pg = st.navigation(pages)

pg.run()

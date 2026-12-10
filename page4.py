
"""Page 4: Profil anggota. Ubah daftar ANGGOTA di bawah ini."""

import streamlit as st

ANGGOTA = [
    {
        "nama": "Alya Ghaniya Denita",
        "nim": "021002405010",
        "bagian": "Page 1: Beranda",
        "foto": "alya1.jpeg"
    },
    {
        "nama": "Nasywa Amalia",
        "nim": "021002405025",
        "bagian": "Page 2: Data & grafik",
        "foto": "nasywa.jpeg"
    },
    {
        "nama": "Faghifari Algebra Santoso",
        "nim": "021002405028",
        "bagian": "Page 3: Bandingkan",
        "foto": "gibran.jpeg"
    },
    {
        "nama": "Abid Izzan Bahrillana",
        "nim": "021002405029",
        "bagian": "Page 4: Profil anggota",
        "foto": "izzan1.jpeg"
    },
]

# ==================================================
# HEADER
# ==================================================

st.title("Meet Our Team!")

st.caption("Kelompok 3 | 4 Members")

# SLOGAN
st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px;
        margin:10px 0 25px 0;
        background-color:#FCE5EC;
        border-radius:12px;
        border-left:5px solid #C76F91;
    ">
        <p style="
            color:#C76F91;
            font-size:19px;
            font-weight:600;
            font-style:italic;
            margin:0;
            letter-spacing:0.5px;
        ">
            "Together, we explore. Together, we innovate."
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================================================
# TEAM MEMBERS
# ==================================================

for kolom, a in zip(st.columns(4), ANGGOTA):

    with kolom, st.container(border=True):

        if a["foto"]:
            st.image(a["foto"], use_container_width=True)

        else:
            inisial = "".join(
                x[0] for x in a["nama"].split()[:2]
            ).upper()

            st.markdown(
                f"""
                <div style="
                    width:84px;
                    height:84px;
                    border-radius:50%;
                    background:#C76F91;
                    color:#FFFFFF;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    font-size:28px;
                    font-weight:600;
                    margin:0 auto 12px;
                ">
                    {inisial}
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown(
            f"""
            <div style="text-align:center">
                <b>{a['nama']}</b><br>
                <small>NIM {a['nim']}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
            <div style="
                text-align:center;
                margin-top:8px;
                color:#C76F91;
            ">
                <small>{a['bagian']}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

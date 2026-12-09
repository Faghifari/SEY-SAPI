"""Page 4: Profil anggota. Ubah daftar ANGGOTA di bawah ini."""
import streamlit as st

ANGGOTA = [
    {"nama": "Alya Ghaniya Denita", "nim": "021002405010", "bagian": "Page 1: Beranda", "foto": "alya.jpeg"},
    {"nama": "Nasywa Amalia", "nim": "021002405025", "bagian": "Page 2: Data & grafik", "foto": "nasywa.jpeg"},
    {"nama": "Faghifari Algebra Santoso", "nim": "021002405028", "bagian": "Page 3: Bandingkan", "foto": "gibran.jpeg"},
    {"nama": "Muhammad Abid Izzan Bahrillana", "nim": "021002405029", "bagian": "Page 4: Profil anggota", "foto": "izan.jpeg"},
]

st.title("Profil anggota")
st.caption("Kelompok 6, 4 anggota")

for kolom, a in zip(st.columns(4), ANGGOTA):
    with kolom, st.container(border=True):
        if a["foto"]:
            st.image(a["foto"])
        else:
            inisial = "".join(x[0] for x in a["nama"].split()[:2]).upper()
            st.markdown(
                f"<div style='width:84px;height:84px;border-radius:50%;background:#14213D;color:#F6EFDD;"
                f"display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:600;"
                f"margin:0 auto 12px'>{inisial}</div>",
                unsafe_allow_html=True,
            )
        st.markdown(f"<div style='text-align:center'><b>{a['nama']}</b><br><small>NIM {a['nim']}</small></div>", unsafe_allow_html=True)
        st.markdown(f"<div style='text-align:center;margin-top:8px'><small>{a['bagian']}</small></div>", unsafe_allow_html=True)

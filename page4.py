"""Page 4: Profil anggota. Ubah daftar ANGGOTA di bawah ini."""
import streamlit as st

ANGGOTA = [
    {"nama": "Rizki Tanza Linuwih", "nim": "021002401020", "bagian": "Page 1: Beranda", "foto": None},
    {"nama": "Arwa", "nim": "isi NIM", "bagian": "Page 2: Data & grafik", "foto": None},
    {"nama": "Viola", "nim": "isi NIM", "bagian": "Page 3: Bandingkan", "foto": None},
    {"nama": "Anggota 4", "nim": "isi NIM", "bagian": "Page 4: Profil anggota", "foto": None},
]
# Foto: simpan file di folder yang sama, lalu isi, contoh: "arwa.jpg"

st.title("Profil anggota")
st.caption("Kelompok 5, 4 anggota")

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

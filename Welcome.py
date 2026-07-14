"""
Home — Winter School welcome.
AI Winter School 2026 · Day 3 · Coding Agents Tutorial

Run it:   cd challenge_app && streamlit run streamlit_app.py
"""
import os

import streamlit as st

st.set_page_config(page_title="Winter School · Genomic Selection", page_icon="🌱", layout="centered")

_IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "winter.png")

# ---- header ---------------------------------------------------------------
left, mid, right = st.columns([1, 2, 1])
with mid:
    if os.path.exists(_IMG):
        st.image(_IMG, width="stretch")

st.markdown(
    "<h1 style='text-align:center;margin-bottom:0'>2026 Winter School in AI<br>and Predictive Agriculture</h1>"
    "<h3 style='text-align:center;color:#2E7D32;margin-top:0.2rem'>Coding Agents Tutorial</h3>",
    unsafe_allow_html=True,
)

st.divider()

# ---- the one idea ---------------------------------------------------------
st.markdown(
    "<p style='text-align:center;font-size:1.25rem'>"
    "Build a <b>genomic selection pipeline</b> — predict a plant or animal trait from its DNA."
    "</p>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align:center;color:#555'>"
    "🟢 Start small — pick a dataset with few SNPs so it runs in seconds."
    "</p>",
    unsafe_allow_html=True,
)

st.divider()

# ---- where to go next -----------------------------------------------------
st.markdown(
    "<p style='text-align:center'>"
    "👈 In the sidebar: open <b>🧭 The Flow</b> for the recipe and the data, "
    "then post your result on <b>🏁 Results</b>."
    "</p>",
    unsafe_allow_html=True,
)

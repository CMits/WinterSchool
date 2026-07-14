"""🏁 Results — submit what you built, and see the whole class's wall."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from lib.data import BENCHMARK, MODEL_CHOICES, SPECIES_NAMES
from lib.storage import BACKEND_NAME, add_result, get_results

st.set_page_config(page_title="Results", page_icon="🏁", layout="wide")

st.title("🏁 Results wall")
st.caption("Not a leaderboard to win — a wall to share. Post what you built, however far you got.")

# --------------------------------------------------------------------------- #
#  Submission form
# --------------------------------------------------------------------------- #
with st.form("submit", clear_on_submit=True):
    st.markdown("#### ➕ Add your result")
    c1, c2 = st.columns(2)
    with c1:
        nickname = st.text_input("Nickname (optional)", placeholder="e.g. Team Sorghum")
        dataset = st.selectbox("Dataset / species", SPECIES_NAMES + ["Other"])
        r = st.number_input("Accuracy — Pearson r", min_value=-0.5, max_value=1.0,
                             value=0.60, step=0.01, format="%.3f",
                             help="Correlation between predicted and real trait under cross-validation.")
    with c2:
        models = st.multiselect("Model(s) you used", MODEL_CHOICES)
        other_model = st.text_input("…or type another model", placeholder="e.g. my custom CNN")
        note = st.text_area("One-line note — what did you try? (optional)",
                            placeholder="Subsampled 3k SNPs, ensembled GBLUP + XGBoost.", height=120)
    submitted = st.form_submit_button("🚀 Post to the wall", type="primary",
                                      width="stretch")

if submitted:
    chosen = ", ".join(models + ([other_model] if other_model.strip() else [])) or "—"
    add_result(
        {
            "nickname": nickname.strip() or "anonymous",
            "dataset": dataset,
            "models": chosen,
            "r": round(float(r), 3),
            "note": note.strip(),
        }
    )
    st.success("Posted! Scroll down to find yourself on the wall. 🎉")
    st.balloons()

# --------------------------------------------------------------------------- #
#  The wall
# --------------------------------------------------------------------------- #
head, refresh = st.columns([4, 1])
head.markdown("### 🧑‍🌾 The wall")
if refresh.button("🔄 Refresh", width="stretch"):
    st.rerun()

df = get_results()

if df.empty:
    st.info("No results yet — be the first to post one above!", icon="📭")
else:
    df = df.sort_values("r", ascending=False, na_position="last").reset_index(drop=True)
    best = df.iloc[0]
    m1, m2, m3 = st.columns(3)
    m1.metric("Submissions", len(df))
    m2.metric("Top r on the wall", f"{best['r']:.3f}", help=f"by {best['nickname']}")
    m3.metric("Paper benchmark", f"r ≈ {BENCHMARK['mean_r']}")
    st.caption(f"Reproducing r ≈ {BENCHMARK['mean_r']} means the pipeline is right. "
               "Everything past that is bragging rights. 😄")

    st.divider()
    cols_per_row = 3
    for start in range(0, len(df), cols_per_row):
        row = st.columns(cols_per_row)
        for col, (_, entry) in zip(row, df.iloc[start:start + cols_per_row].iterrows()):
            with col:
                with st.container(border=True):
                    st.markdown(f"**{entry['nickname']}** · `{entry['dataset']}`")
                    rval = entry["r"]
                    st.markdown(f"### r = {rval:.3f}" if rval == rval else "### r = —")
                    st.caption(f"🧠 {entry['models']}")
                    if entry.get("note"):
                        st.write(entry["note"])
                    st.caption(f"🕑 {entry['ts']}")

st.divider()
st.caption(f"Storage backend: **{BACKEND_NAME}**. "
           "Locally this saves to a SQLite file; deployed, it shares one Google Sheet for the whole room.")

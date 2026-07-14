"""🧭 The Flow — recommended pipeline, speed tips, and 'build it however you like'."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import streamlit as st

from lib.data import MODELS, PAPER, SPECIES, SPEED_BADGE, ZENODO_DIRECT

st.set_page_config(page_title="The Flow", page_icon="🧭", layout="wide")

st.title("🧭 The Flow")
st.caption("A recipe that reliably lands a good score. Not the only way — just a solid default.")

# ---- the paper & data -----------------------------------------------------
st.markdown("### 📄 The paper & data")
st.markdown(
    f"**{PAPER['title']}**  \n*{PAPER['venue']}*\n\n"
    f"- 📖 Paper: [{PAPER['url']}]({PAPER['url']})\n"
    f"- 💻 Code: [{PAPER['github']}]({PAPER['github']})\n"
    f"- 📦 All data: [{PAPER['zenodo']}]({PAPER['zenodo']})"
)
st.caption(
    "Quick download: each small species is two CSVs at "
    f"`{ZENODO_DIRECT}<code>X.csv` (SNPs) and `<code>Y.csv` (traits) — e.g. `wheatX.csv`, `wheatY.csv`."
)

st.markdown("#### 🧬 Pick a dataset — **start small**")
st.caption("Fewer SNPs = runs in seconds. Begin with a 🟢 dataset; leave 🔴 Maize / Barley until it all works.")
df = pd.DataFrame(
    [{
        "Species": s["name"],
        "Lines": f"{s['lines']:,}",
        "SNPs": f"{s['snps']:,}",
        "Speed": SPEED_BADGE[s["speed"]],
    } for s in SPECIES]
)
st.dataframe(df, hide_index=True, width="stretch")
st.success("**First pick: Loblolly Pine** (4,782 SNPs) or **Wheat** (12,546) — small enough to finish fast.",
           icon="🟢")

st.divider()

# ---- the pipeline ---------------------------------------------------------
st.markdown("### 🧩 An example pipeline, end to end")
st.caption("Just **one example** recipe — you don't have to follow it exactly. Build it however you like.")
st.markdown(
    "<div style='font-size:1.15rem;line-height:2.3'>"
    "1️⃣ <b>Load</b> SNPs + trait &nbsp;→&nbsp; "
    "2️⃣ <b>QC</b> — MAF filter (drop rare SNPs) &nbsp;→&nbsp; "
    "3️⃣ <i>(optional)</i> subsample SNPs for speed &nbsp;→&nbsp; "
    "4️⃣ <b>Pick models</b> (start with GBLUP) &nbsp;→&nbsp; "
    "5️⃣ <b>5-fold cross-validation</b> &nbsp;→&nbsp; "
    "6️⃣ <b>Score</b> — Pearson r &nbsp;→&nbsp; "
    "7️⃣ <b>Ensemble</b> (average predictions) &nbsp;→&nbsp; "
    "8️⃣ <b>Visualise</b> &nbsp;→&nbsp; "
    "9️⃣ <b>Post to 🏁 Results</b>"
    "</div>",
    unsafe_allow_html=True,
)
st.warning(
    "**The #1 gotcha — data leakage.** Do QC / SNP selection / scaling **inside** each CV fold, "
    "using only the training plants. Filtering or scaling on the *whole* dataset before you split "
    "leaks test info and inflates your r. If a score looks too good, this is usually why.",
    icon="⚠️",
)

# ---- speed tips -----------------------------------------------------------
st.markdown("### ⏱️ Genomic-selection models — how fast do they run?")
st.caption("Reach for a fast one while you iterate; try the slower ones for your final run.")
a, b, c = st.columns(3)
with a:
    st.markdown("#### 🟢 Fast to run")
    st.markdown("\n".join(f"- {m}" for m in MODELS["fast"]))
    st.caption("Near-instant. GBLUP is the usual first pick on genomic data.")
with b:
    st.markdown("#### 🟡 Medium")
    st.markdown("\n".join(f"- {m}" for m in MODELS["ok"]))
    st.caption("Tree models & kernels — a bit slower, and often nudge the ensemble up.")
with c:
    st.markdown("#### 🔴 Slow")
    st.markdown("\n".join(f"- {m}" for m in MODELS["slow"]))
    st.caption("The Bayesian samplers are accurate but can take **minutes** — save them for later.")
st.info(
    "Two levers to keep it snappy: **pick a small dataset** (Pine / Wheat) and **subsample SNPs** "
    "(e.g. a random 3,000) while you iterate. Scale up only for your final run.", icon="⚡",
)

# ---- build it however you like -------------------------------------------
st.markdown("### 🛠️ Wrap it in *anything* — be creative")
st.markdown(
    "The model is half the challenge; the other half is making something a non-coder could use "
    "and that you'd be proud to show the class. Pick whatever fits:"
)
g1, g2 = st.columns(2)
with g1:
    st.markdown(
        "- **Streamlit** — fastest path to an interactive Python app (this app is one)\n"
        "- **R Shiny** — if you liked the Posit/RStudio flow from this morning\n"
        "- **Plain HTML + JS** — a single self-contained page, easy to share\n"
    )
with g2:
    st.markdown(
        "- **Electron / Tauri** — a real desktop app, for the ambitious\n"
        "- **A notebook + nice plots** — a clean report or dashboard\n"
        "- **Something we haven't thought of** — surprise us\n"
    )

# ---- goals ----------------------------------------------------------------
st.markdown("### 🎯 Goal ideas to aim at")
st.markdown(
    "1. A pipeline with **CV + 3 models**, built so a **4th model slots in with one line**.\n"
    "2. An **explanatory app** that shows *how genomic selection works* — walk through the steps visually.\n"
    "3. An **ensemble** that beats every single model.\n"
    "4. Add a **simple neural net (MLP)**.\n"
    "5. Add a **CNN** that convolves along the SNPs.\n"
    "6. **Do something cool** — a game, an animation, a what-if explorer.\n"
)
st.markdown("You're free to try **anything** — do whatever you think is cool. 🌱")

st.divider()
st.markdown(
    "<h1 style='text-align:center;color:#2E7D32;margin-top:1rem'>Let the vibe coding begin 🚀</h1>",
    unsafe_allow_html=True,
)

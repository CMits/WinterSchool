"""
Shared constants for the Challenge & Results app.

Everything about the EasyGeSe benchmark resource lives here so the three pages
(Challenge / Flow / Results) all speak the same language.

Source: Quesada-Traver et al. (2025), "EasyGeSe: a resource for benchmarking
genomic prediction methods", BMC Genomics.
  Paper : https://pmc.ncbi.nlm.nih.gov/articles/PMC12551357/
  Code  : https://github.com/cquesadat/EasyGeSe/
  Data  : https://zenodo.org/records/15348871
"""

PAPER = {
    "title": "EasyGeSe: a resource for benchmarking genomic prediction methods",
    "venue": "BMC Genomics (2025)",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12551357/",
    "github": "https://github.com/cquesadat/EasyGeSe/",
    "zenodo": "https://zenodo.org/records/15348871",
}

# The paper's overall predictive-ability (Pearson r) across all species/models.
BENCHMARK = {
    "mean_r": 0.62,
    "min_r": -0.08,
    "max_r": 0.96,
}

# Direct-download record the existing app/app.py already uses (speciesX.csv / speciesY.csv).
# Handy for a quick no-clone download of the smaller sets.
ZENODO_DIRECT = "https://zenodo.org/record/8041805/files/"

# One row per EasyGeSe species. `snps` drives the "start small" guidance.
#   code   -> the short name used in the speciesX.csv / speciesY.csv direct downloads
#   speed  -> "fast" | "ok" | "big" (big = don't run live on the full marker set)
SPECIES = [
    {"name": "Loblolly Pine", "code": "pine",    "lines": 926,  "snps": 4782,   "speed": "fast"},
    {"name": "Wheat",         "code": "wheat",   "lines": 371,  "snps": 12546,  "speed": "fast"},
    {"name": "Common Bean",   "code": "bean",    "lines": 444,  "snps": 16708,  "speed": "fast"},
    {"name": "Soybean",       "code": "soybean", "lines": 346,  "snps": 20526,  "speed": "ok"},
    {"name": "Eastern Oyster","code": "oyster",  "lines": 372,  "snps": 20745,  "speed": "ok"},
    {"name": "Lentil",        "code": "lentil",  "lines": 324,  "snps": 23590,  "speed": "ok"},
    {"name": "Rice",          "code": "rice",    "lines": 352,  "snps": 27232,  "speed": "ok"},
    {"name": "Pig",           "code": "pig",     "lines": 1709, "snps": 39308,  "speed": "ok"},
    {"name": "Barley",        "code": "barley",  "lines": 1438, "snps": 176064, "speed": "big"},
    {"name": "Maize",         "code": "maize",   "lines": 4421, "snps": 201896, "speed": "big"},
]

SPECIES_NAMES = [s["name"] for s in SPECIES]

# Models attendees might try, grouped by how fast they run. Used on the Flow page
# and as the pick-list on the Results submission form.
MODELS = {
    "fast": ["GBLUP / Ridge", "Bayesian Ridge (fast variant)", "Lasso"],
    "ok":   ["XGBoost", "LightGBM", "Random Forest", "SVR", "RKHS"],
    "slow": ["BayesA", "BayesB", "BayesC", "Bayesian LASSO"],
    "extra":["MLP (neural net)", "CNN over SNPs", "Ensemble (average)"],
}

MODEL_CHOICES = MODELS["fast"] + MODELS["ok"] + MODELS["slow"] + MODELS["extra"]

SPEED_BADGE = {"fast": "🟢 fast", "ok": "🟡 medium", "big": "🔴 big — slow"}

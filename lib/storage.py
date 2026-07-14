"""
Storage for the Results wall — one small interface, two backends, text only.

    add_result(record)  -> None
    get_results()       -> pandas.DataFrame

Backend is chosen automatically:
  * No Streamlit secrets  -> LOCAL: a SQLite file. Zero setup; great for rehearsing.
  * Secrets present       -> CLOUD: append rows to a Google Sheet via gspread. Single
                             Google account, always-on, persistent — the simplest option
                             for a Streamlit Community Cloud deploy.

Both backends return the SAME DataFrame shape:
    columns = [ts, nickname, dataset, models, r, note]
"""
from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone

import pandas as pd
import streamlit as st

COLUMNS = ["ts", "nickname", "dataset", "models", "r", "note"]


def _now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M")


# --------------------------------------------------------------------------- #
#  Backend selection
# --------------------------------------------------------------------------- #
def _has_cloud() -> bool:
    try:
        return "gcp_service_account" in st.secrets and "sheet" in st.secrets
    except Exception:
        return False


USING_CLOUD = _has_cloud()
BACKEND_NAME = "Google Sheet (shared)" if USING_CLOUD else "local SQLite"


# --------------------------------------------------------------------------- #
#  LOCAL backend — SQLite
# --------------------------------------------------------------------------- #
_DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "results.db")


def _db():
    os.makedirs(os.path.dirname(_DB_PATH), exist_ok=True)
    conn = sqlite3.connect(_DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS results (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               ts TEXT, nickname TEXT, dataset TEXT, models TEXT,
               r REAL, note TEXT)"""
    )
    return conn


def _local_add(record: dict) -> None:
    with _db() as conn:
        conn.execute(
            "INSERT INTO results (ts, nickname, dataset, models, r, note) "
            "VALUES (?,?,?,?,?,?)",
            (record["ts"], record["nickname"], record["dataset"],
             record["models"], record["r"], record["note"]),
        )
        conn.commit()


def _local_get() -> pd.DataFrame:
    with _db() as conn:
        rows = conn.execute(
            "SELECT ts, nickname, dataset, models, r, note FROM results"
        ).fetchall()
    return pd.DataFrame(rows, columns=COLUMNS)


# --------------------------------------------------------------------------- #
#  CLOUD backend — Google Sheet via gspread
# --------------------------------------------------------------------------- #
@st.cache_resource(show_spinner=False)
def _worksheet():
    import gspread
    from google.oauth2.service_account import Credentials

    scopes = ["https://www.googleapis.com/auth/spreadsheets"]
    creds = Credentials.from_service_account_info(
        dict(st.secrets["gcp_service_account"]), scopes=scopes
    )
    gc = gspread.authorize(creds)
    sh = gc.open_by_url(st.secrets["sheet"]["url"])
    ws = sh.sheet1
    if not ws.row_values(1):  # first ever run: write the header row
        ws.append_row(COLUMNS)
    return ws


def _cloud_add(record: dict) -> None:
    _worksheet().append_row(
        [record["ts"], record["nickname"], record["dataset"],
         record["models"], record["r"], record["note"]],
        value_input_option="RAW",
    )
    _cloud_get.clear()  # bust the read cache so the new row shows immediately


@st.cache_data(ttl=8, show_spinner=False)
def _cloud_get() -> pd.DataFrame:
    records = _worksheet().get_all_records()
    if not records:
        return pd.DataFrame(columns=COLUMNS)
    df = pd.DataFrame(records)
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = None
    return df[COLUMNS]


# --------------------------------------------------------------------------- #
#  Public interface
# --------------------------------------------------------------------------- #
def add_result(record: dict) -> None:
    """Persist one submission. `record` needs: nickname, dataset, models, r, note."""
    record = {**record, "ts": _now_iso()}
    if USING_CLOUD:
        _cloud_add(record)
    else:
        _local_add(record)


def get_results() -> pd.DataFrame:
    """All submissions as a DataFrame with columns: ts, nickname, dataset, models, r, note."""
    df = _cloud_get() if USING_CLOUD else _local_get()
    if df.empty:
        return df
    df["r"] = pd.to_numeric(df["r"], errors="coerce")
    return df

import streamlit as st
import pandas as pd
import numpy as np
import json
import re

# ──────────────────────────────────────────────────────────────────────────────
# Page config — no sidebar
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Seller Product Intelligence | Matchmaking Dashboard",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ──────────────────────────────────────────────────────────────────────────────
# Global CSS  — all hex, no CSS vars inside st.markdown HTML
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Cambria Math is a Windows system font — no import required */

html, body, [class*="css"], [data-testid="stAppViewContainer"],
[data-testid="stMain"], [data-testid="stVerticalBlock"] {
    font-family: 'Cambria Math', Cambria, Georgia, serif !important;
    background-color: #0d1117 !important;
    color: #e6edf3 !important;
}
#MainMenu, footer, header, [data-testid="collapsedControl"],
[data-testid="stSidebar"] { display: none !important; }

.block-container { padding: 1.5rem 2.5rem 3rem 2.5rem !important; max-width: 1600px !important; }

/* ── Hero ── */
.hero-wrap {
    background: linear-gradient(135deg, #0d1117 0%, #0c2340 45%, #0a1d2b 100%);
    border: 1px solid #1c3a5a;
    border-radius: 18px;
    padding: 1.75rem 2.5rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero-wrap::before {
    content: ''; position: absolute; top: -70px; right: -70px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(88,166,255,0.13) 0%, transparent 70%);
    border-radius: 50%; pointer-events: none;
}
.hero-wrap::after {
    content: ''; position: absolute; bottom: -90px; left: 30%;
    width: 340px; height: 220px;
    background: radial-gradient(ellipse, rgba(0,212,170,0.07) 0%, transparent 70%);
    pointer-events: none;
}
.hero-title {
    font-size: 1.9rem; font-weight: 800; letter-spacing: -0.5px; line-height: 1.2;
    background: linear-gradient(90deg, #58a6ff 0%, #00d4aa 55%, #bc8cff 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; margin: 0 0 0.65rem 0;
}
.hero-row { display: flex; align-items: center; gap: 0.7rem; flex-wrap: wrap; }
.hero-badge {
    display: inline-flex; align-items: center; gap: 0.35rem;
    background: rgba(88,166,255,0.12); border: 1px solid rgba(88,166,255,0.28);
    border-radius: 20px; padding: 0.2rem 0.85rem;
    font-size: 0.78rem; font-weight: 600; color: #58a6ff; white-space: nowrap;
}
.hero-badge-green { background: rgba(63,185,80,0.12); border-color: rgba(63,185,80,0.28); color: #3fb950; }

/* ── Section header ── */
.sec-header {
    display: flex; align-items: flex-start; gap: 0.85rem;
    margin: 2.2rem 0 1rem 0; padding-bottom: 0.75rem;
    border-bottom: 1px solid #30363d;
}
.sec-icon {
    width: 40px; height: 40px; border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.15rem; flex-shrink: 0; margin-top: 2px;
}
.sec-icon-blue   { background: rgba(88,166,255,0.15);  border: 1px solid rgba(88,166,255,0.35); }
.sec-icon-teal   { background: rgba(0,212,170,0.15);   border: 1px solid rgba(0,212,170,0.35); }
.sec-icon-purple { background: rgba(188,140,255,0.15); border: 1px solid rgba(188,140,255,0.35); }
.sec-icon-orange { background: rgba(255,140,66,0.15);  border: 1px solid rgba(255,140,66,0.35); }
.sec-title {
    font-size: 1.45rem; font-weight: 700; color: #e6edf3;
    font-family: 'Cambria Math', Cambria, Georgia, serif !important;
    letter-spacing: -0.2px; margin: 0 0 0.25rem 0; line-height: 1.3;
}
.sec-sub { font-size: 0.8rem; color: #8b949e; margin: 0; line-height: 1.4; font-family: 'Cambria Math', Cambria, Georgia, serif !important; }

/* ── KPI cards ── */
.kpi-card {
    background: #1c2230; border: 1px solid #30363d; border-radius: 14px;
    padding: 1.2rem 1.4rem 1.1rem; position: relative; overflow: hidden;
    transition: transform 0.18s ease, box-shadow 0.18s ease; height: 100%;
}
.kpi-card:hover { transform: translateY(-3px); box-shadow: 0 10px 36px rgba(0,0,0,0.45); }
.kpi-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0;
    height: 3px; border-radius: 14px 14px 0 0;
}
.kpi-blue::before   { background: linear-gradient(90deg, #58a6ff, #1f6feb); }
.kpi-teal::before   { background: linear-gradient(90deg, #00d4aa, #00897b); }
.kpi-green::before  { background: linear-gradient(90deg, #3fb950, #2ea043); }
.kpi-red::before    { background: linear-gradient(90deg, #f85149, #da3633); }
.kpi-purple::before { background: linear-gradient(90deg, #bc8cff, #8957e5); }
.kpi-orange::before { background: linear-gradient(90deg, #ff8c42, #c95e00); }
.kpi-amber::before  { background: linear-gradient(90deg, #e3b341, #bd8e11); }

.kpi-lbl {
    font-size: 0.7rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.09em; color: #8b949e; margin-bottom: 0.55rem;
}
.kpi-val {
    font-size: 2.1rem; font-weight: 800; line-height: 1;
    letter-spacing: -1.5px; color: #e6edf3; margin-bottom: 0.25rem;
}
.kpi-note { font-size: 0.71rem; color: #6e7681; }

/* ── Unit-variance highlight badge ── */
.unit-var-badge {
    display: inline-flex; align-items: center; gap: 0.4rem;
    background: rgba(227,179,65,0.12); border: 1px solid rgba(227,179,65,0.35);
    border-radius: 8px; padding: 0.18rem 0.7rem;
    font-size: 0.72rem; font-weight: 700; color: #e3b341;
    text-transform: uppercase; letter-spacing: 0.06em;
}

/* ── Tabs ── */
[data-testid="stTabs"] {
    margin-top: 0.5rem;
}
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: #161b22 !important;
    border-bottom: 2px solid #30363d !important;
    gap: 0.25rem;
    padding: 0 0.5rem;
    border-radius: 12px 12px 0 0;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 3px solid transparent !important;
    color: #8b949e !important;
    font-family: 'Cambria Math', Cambria, Georgia, serif !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
    padding: 0.75rem 1.5rem !important;
    border-radius: 0 !important;
    transition: color 0.2s, border-color 0.2s;
}
[data-testid="stTabs"] [data-baseweb="tab"]:hover {
    color: #e6edf3 !important;
    border-bottom-color: #30363d !important;
    background: rgba(88,166,255,0.05) !important;
}
[data-testid="stTabs"] [aria-selected="true"] {
    color: #58a6ff !important;
    border-bottom: 3px solid #58a6ff !important;
    background: transparent !important;
}
[data-testid="stTabs"] [data-baseweb="tab-panel"] {
    background: transparent !important;
    padding: 1.25rem 0 0 0 !important;
}

/* ── Streamlit widget overrides ── */
[data-testid="metric-container"] {
    background: #1c2230 !important; border: 1px solid #30363d !important;
    border-radius: 12px !important; padding: 1rem 1.2rem !important;
}
/* Markdown p inside custom html blocks */
.sec-title, .sec-sub, .kpi-lbl, .kpi-val, .kpi-note, .hero-title, .hero-badge, .detail-card-header, .log-label { font-family: 'Cambria Math', Cambria, Georgia, serif !important; }
[data-testid="stMetricValue"] { font-size: 1.9rem !important; font-weight: 800 !important; color: #e6edf3 !important; }
[data-testid="stMetricLabel"] { font-size: 0.7rem !important; font-weight: 700 !important; text-transform: uppercase; letter-spacing: 0.07em; color: #8b949e !important; }

[data-testid="stDataFrame"], [data-testid="stDataEditor"] { border-radius: 10px !important; overflow: hidden !important; }

[data-testid="stExpander"] { background: #161b22 !important; border: 1px solid #30363d !important; border-radius: 12px !important; }
[data-testid="stExpander"] summary p { color: #e6edf3 !important; font-weight: 600 !important; font-size: 0.9rem !important; }

[data-testid="stSelectbox"] > div > div,
[data-testid="stMultiSelect"] > div > div {
    background: #1c2230 !important; border-color: #30363d !important;
    color: #e6edf3 !important; border-radius: 8px !important;
}
.stTextInput > div > div > input {
    background: #1c2230 !important; border: 1px solid #30363d !important;
    color: #e6edf3 !important; border-radius: 8px !important;
}
.stButton > button {
    background: linear-gradient(135deg, #1f6feb, #0e4bd2) !important;
    color: #ffffff !important; border: none !important; border-radius: 8px !important;
    font-weight: 700 !important; font-size: 0.84rem !important;
    padding: 0.45rem 1.2rem !important; transition: opacity 0.2s;
}
.stButton > button:hover { opacity: 0.82; }

/* ── Specific styling for Summary CTAs to look like Cards ── */
.summary-cta-grid button {
    border: 1px solid #30363d !important;
    border-radius: 18px !important; /* Rounder corners */
    height: 110px !important; /* Reduced height as note is removed */
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    padding: 0.8rem 1.2rem !important;
    transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s, background-color 0.2s !important;
    text-align: center !important;
    white-space: pre-line !important;
    color: #ffffff !important;
    font-family: 'Cambria Math', serif !important;
}

.summary-cta-grid button:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 30px rgba(0,0,0,0.6) !important;
}

.summary-cta-grid button div {
    color: #ffffff !important;
}

[data-testid="stVerticalBlock"] > div:has(button[key^="v4_btn_"]) {
    margin-bottom: -0.5rem !important;
}

[data-testid="stCheckbox"] label p,
[data-testid="stRadio"] label p { color: #e6edf3 !important; font-size: 0.88rem !important; }

.stCaption, [data-testid="stCaptionContainer"] { color: #8b949e !important; font-size: 0.78rem !important; }
hr { border-color: #30363d !important; }
[data-testid="stAlert"] { border-radius: 10px !important; border: 1px solid #30363d !important; }
h1, h2, h3, h4, h5, h6 { color: #e6edf3 !important; font-family: 'Cambria Math', Cambria, Georgia, serif !important; }

/* st.table */
table { background: #1c2230 !important; border-collapse: collapse !important; width: 100% !important; }
thead tr { background: rgba(88,166,255,0.1) !important; }
th {
    background: rgba(88,166,255,0.12) !important;
    color: #58a6ff !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    padding: 0.75rem 1.1rem !important;
    border-bottom: 1px solid #30363d !important;
    text-align: center !important;
    font-family: 'Cambria Math', Cambria, Georgia, serif !important;
}
td {
    padding: 0.65rem 1.1rem !important;
    color: #e6edf3 !important;
    border-bottom: 1px solid #22272e !important;
    font-size: 0.9rem !important;
    text-align: center !important;
    font-family: 'Cambria Math', Cambria, Georgia, serif !important;
}
/* Keep the row-label (index) column left-aligned */
th:first-child, td:first-child {
    text-align: left !important;
    font-weight: 600 !important;
}
tr:last-child td { border-bottom: none !important; }
tr:hover td { background: rgba(88,166,255,0.05) !important; }

/* Widget labels */
[data-testid="stSelectbox"] label p,
[data-testid="stMultiSelect"] label p,
[data-testid="stTextInput"] label p,
[data-testid="stNumberInput"] label p {
    color: #8b949e !important; font-size: 0.75rem !important;
    font-weight: 700 !important; text-transform: uppercase; letter-spacing: 0.07em;
    font-family: 'Cambria Math', Cambria, Georgia, serif !important;
}

/* Log detail cards (inline inspector) */
.detail-card {
    background: #161b22; border: 1px solid #30363d; border-radius: 12px;
    padding: 1.1rem 1.4rem; margin-bottom: 0.75rem;
}
.detail-card-header {
    font-size: 0.72rem; font-weight: 700; color: #58a6ff;
    text-transform: uppercase; letter-spacing: 0.09em;
    margin-bottom: 0.65rem; display: flex; align-items: center; gap: 0.5rem;
}
.detail-product-name {
    font-size: 0.95rem; font-weight: 700; color: #e6edf3; margin-bottom: 0.4rem;
}
.detail-meta {
    font-size: 0.78rem; color: #8b949e; margin-bottom: 0.75rem;
    display: flex; gap: 1rem; flex-wrap: wrap;
}
.detail-tag {
    display: inline-block; padding: 0.12rem 0.6rem; border-radius: 6px;
    font-size: 0.71rem; font-weight: 600;
}
.tag-match   { background: rgba(63,185,80,0.15);  color: #3fb950; border: 1px solid rgba(63,185,80,0.3); }
.tag-nomatch { background: rgba(248,81,73,0.15);  color: #f85149; border: 1px solid rgba(248,81,73,0.3); }
.tag-tie     { background: rgba(255,140,66,0.15); color: #ff8c42; border: 1px solid rgba(255,140,66,0.3); }
.log-box {
    background: #0d1117; border: 1px solid #30363d; border-radius: 8px;
    padding: 0.8rem 1rem; font-size: 0.82rem; color: #c9d1d9;
    line-height: 1.55; overflow-y: auto; max-height: 160px;
}
.log-box em { color: #6e7681; }
.log-box ol { margin: 0; padding-left: 1.2rem; }
.log-box li { margin-bottom: 0.25rem; }
.log-label  { font-size: 0.71rem; font-weight: 700; color: #8b949e; text-transform: uppercase; letter-spacing: 0.07em; margin: 0.65rem 0 0.3rem 0; }

/* Footer */
.dash-footer {
    text-align: center; padding: 1.25rem 0 0.5rem 0;
    border-top: 1px solid #30363d; color: #6e7681;
    font-size: 0.72rem; letter-spacing: 0.08em;
    margin-top: 2.5rem; text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)

DATA_PATH = "matchmaking_results.csv"

# ──────────────────────────────────────────────────────────────────────────────
# Load data
# ──────────────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)

    for c in ["seller_glid", "file_id", "pc_item_id"]:
        if c in df.columns:
            df[c] = df[c].astype(str).str.replace(r"\.0$", "", regex=True).replace("nan", "")

    for c in [
        "price", "initial_price", "catalog_price",
        "absolute_discrepancy_initial_price", "percentage_discrepancy_initial_price",
        "input_token_count", "output_token_count", "match_score",
        "tied_products_count", "final_matched_count"
    ]:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    for c in ["seller_name", "product_name", "Search Query", "variant_name_matched",
              "match_justification", "error_log", "in_stock", "price_unit", "catalog_unit"]:
        if c in df.columns:
            df[c] = df[c].astype(str).replace({"nan": ""}).fillna("").str.strip()

    df["stock_status"] = df["in_stock"] if "in_stock" in df.columns else "NA"

    if "pc_item_id" in df.columns:
        df["is_catalog_matched"] = (
            df["pc_item_id"].notna()
            & (df["pc_item_id"].astype(str).str.strip() != "")
            & (df["pc_item_id"].astype(str).str.lower() != "nan")
        )
    else:
        df["is_catalog_matched"] = False

    if "error_log" in df.columns:
        df["has_error"] = (
            df["error_log"].astype(str).str.strip().ne("")
            & (df["error_log"].astype(str).str.lower() != "nan")
        )
    else:
        df["has_error"] = False

    if "final_matched_count" in df.columns:
        df["has_ties"] = df["final_matched_count"].fillna(0) > 1
        df["catalog_matching_status"] = df["final_matched_count"].fillna(0).apply(
            lambda x: "Match" if x == 1 else ("Tie" if x > 1 else "No Match")
        )
    elif "tied_products_count" in df.columns:
        df["has_ties"] = df["tied_products_count"].fillna(0) > 1
        df["catalog_matching_status"] = df.apply(
            lambda r: "Tie" if r.get("has_ties") else ("Match" if r.get("is_catalog_matched") else "No Match"),
            axis=1
        )
    else:
        df["has_ties"] = False
        df["catalog_matching_status"] = df["is_catalog_matched"].map({True: "Match", False: "No Match"})

    df["specs_from_call"] = (
        df["specs"].astype(str).replace({"nan": ""}).fillna("").str.strip()
        if "specs" in df.columns else ""
    )

    def try_parse_json(x):
        if pd.isna(x): return None
        if isinstance(x, (list, dict)): return x
        s = str(x).strip()
        if not s or s.lower() == "nan": return None
        try: return json.loads(s)
        except: return None

    def extract_product_specs(row):
        target_id = str(row.get("pc_item_id", "")).strip()
        if not target_id or target_id.lower() == "nan": return ""
        candidates = try_parse_json(row.get("API Shortlist", ""))
        if not candidates or not isinstance(candidates, list): return ""
        for cand in candidates:
            cand_id = re.sub(r"\.0$", "", str(cand.get("pc_item_id", ""))).strip()
            if cand_id == target_id:
                specs = cand.get("specification")
                return " | ".join(specs) if isinstance(specs, list) else (str(specs) if specs else "")
        return ""

    df["specs_from_products"] = df.apply(extract_product_specs, axis=1)
    for c in ["tied_products_items", "derivation_logs"]:
        if c in df.columns:
            df[c + "_parsed"] = df[c].apply(try_parse_json)

    return df


df = load_data(DATA_PATH)

# ──────────────────────────────────────────────────────────────────────────────
# Global stats
# ──────────────────────────────────────────────────────────────────────────────
matched_count   = int(df["is_catalog_matched"].sum())
unmatched_count = int((~df["is_catalog_matched"]).sum())
match_rate      = round(matched_count / max(len(df), 1) * 100, 1)
unique_sellers  = int(df["seller_glid"].nunique()) if "seller_glid" in df.columns else 0

# ──────────────────────────────────────────────────────────────────────────────
# Reload + Hero
# ──────────────────────────────────────────────────────────────────────────────
_, rc = st.columns([9, 1])
with rc:
    if st.button("🔄 Reload"):
        st.cache_data.clear()
        st.rerun()

# ──────────────────────────────────────────────────────────────────────────────
# SECTION 0 — Overview KPIs
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header">
  <div class="sec-icon sec-icon-blue">📊</div>
  <div>
    <p class="sec-title">Overview</p>
    <p class="sec-sub">High-level metrics across all records in the dataset</p>
  </div>
</div>
""", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""
    <div class="kpi-card kpi-blue">
      <div class="kpi-lbl">Unique Sellers</div>
      <div class="kpi-val">{unique_sellers:,}</div>
      <div class="kpi-note">Distinct seller GLIDs in dataset</div>
    </div>""", unsafe_allow_html=True)
with k2:
    st.markdown(f"""
    <div class="kpi-card kpi-teal">
      <div class="kpi-lbl">Products from Calls</div>
      <div class="kpi-val">{len(df):,}</div>
      <div class="kpi-note">Total call-identified product lines</div>
    </div>""", unsafe_allow_html=True)
with k3:
    st.markdown(f"""
    <div class="kpi-card kpi-green">
      <div class="kpi-lbl">Catalog Match Found</div>
      <div class="kpi-val">{matched_count:,}</div>
      <div class="kpi-note">{match_rate}% of all products matched</div>
    </div>""", unsafe_allow_html=True)
with k4:
    st.markdown(f"""
    <div class="kpi-card kpi-red">
      <div class="kpi-lbl">No Catalog Match</div>
      <div class="kpi-val">{unmatched_count:,}</div>
      <div class="kpi-note">{round(100 - match_rate, 1)}% remain unmatched</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📦  Stock Status vs Catalog Match",
    "💰  Price Variance",
    "📋  Call Product Logs",
    "🎯  Actionable Summary (Sample)"
])

# ── TAB 1 — Stock Status vs Catalog Match ─────────────────────────────────────
with tab1:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-icon sec-icon-teal">📦</div>
      <div>
        <p class="sec-title">Stock Status vs Catalog Match Analysis</p>
        <p class="sec-sub">Cross-tabulation of inventory position against catalog availability</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    pivot_df = df.pivot_table(
        index="stock_status",
        columns="catalog_matching_status",
        values="product_name",
        aggfunc="count",
        fill_value=0
    )
    for col in ["Match", "No Match", "Tie"]:
        if col not in pivot_df.columns:
            pivot_df[col] = 0

    pivot_df = pivot_df[["Match", "No Match", "Tie"]]
    stock_order = ["in stock", "out of stock", "not sold"]
    pivot_df = pivot_df.reindex(
        [s for s in stock_order if s in pivot_df.index]
        + [i for i in pivot_df.index if i not in stock_order]
    )
    pivot_df["Total"] = pivot_df.sum(axis=1)
    grand_total = pivot_df.sum()
    grand_total.name = "Total Cases"
    available_stock = (
        [s for s in stock_order if s in pivot_df.index]
        + [i for i in pivot_df.index if i not in stock_order]
    )
    final_pivot = pd.concat([pd.DataFrame([grand_total]), pivot_df.reindex(available_stock)])

    st.markdown("##### Summary Count")
    st.table(final_pivot)

    # Actionable KPIs for Tab 1
    k1_df = df[(df["stock_status"] == "in stock") & (df["catalog_matching_status"] == "No Match")]
    k2_df = df[(df["stock_status"].isin(["out of stock", "not sold"])) & (df["catalog_matching_status"] == "Match")]
    k3_df = df[df["stock_status"].isin(["out of stock", "not sold"])]

    ka, kb, kc = st.columns(3)
    with ka:
        st.markdown(f"""
        <div class="kpi-card kpi-blue">
          <div class="kpi-lbl">New Product Addition Opportunity</div>
          <div class="kpi-val">{len(k1_df):,}</div>
          <div class="kpi-note">In Stock but No Product in Catalog</div>
        </div>""", unsafe_allow_html=True)
    with kb:
        st.markdown(f"""
        <div class="kpi-card kpi-amber">
          <div class="kpi-lbl">Mark Out Of Stock (After Confirmation with Seller)</div>
          <div class="kpi-val">{len(k2_df):,}</div>
          <div class="kpi-note">Matched but Seller says OOS/Not Sold</div>
        </div>""", unsafe_allow_html=True)
    with kc:
        st.markdown(f"""
        <div class="kpi-card kpi-purple">
          <div class="kpi-lbl">Alternate Fulfillment Needed</div>
          <div class="kpi-val">{len(k3_df):,}</div>
          <div class="kpi-note">Total Out of Stock & Not Sold cases</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("##### Product Details")
    pd1, pd2 = st.columns(2)
    selected_stock = pd1.selectbox(
        "Filter by Stock Status",
        ["All"] + list(pivot_df.index),
        key="stock_detail_sel"
    )
    selected_match = pd2.selectbox(
        "Filter by Catalog Status",
        ["All", "Match", "No Match", "Tie"],
        key="match_detail_sel"
    )

    detail_view = df.copy()
    if selected_stock != "All":
        detail_view = detail_view[detail_view["stock_status"] == selected_stock]
    if selected_match != "All":
        detail_view = detail_view[detail_view["catalog_matching_status"] == selected_match]

    view_data = detail_view.rename(columns={
        "product_name": "product_name_from_call",
        "variant_name_matched": "product_name_in_catalog"
    })
    show_cols = [c for c in [
        "seller_name", "call_link", "product_name_from_call", "specs_from_call", "stock_status",
        "catalog_matching_status", "pc_item_id", "product_name_in_catalog",
        "specs_from_products", "match_justification"
    ] if c in view_data.columns]

    st.dataframe(
        view_data[show_cols],
        use_container_width=True,
        hide_index=True,
        column_config={
            "call_link": st.column_config.LinkColumn("📞 Call", display_text="Open Link")
        },
        height=380
    )


# ── TAB 2 — Price Variance ────────────────────────────────────────────────────
with tab2:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-icon sec-icon-purple">💰</div>
      <div>
        <p class="sec-title">Price Variance — Call vs Catalog</p>
        <p class="sec-sub">Products where prices are available on both sides for comparison</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if {"initial_price", "catalog_price"}.issubset(set(df.columns)):
        comparable = df[
            df["initial_price"].notna() & df["catalog_price"].notna() & df["is_catalog_matched"]
        ].copy()

        exact_match = low_var = high_var = 0
        if "percentage_discrepancy_initial_price" in comparable.columns:
            v = comparable["percentage_discrepancy_initial_price"].fillna(np.nan)
            exact_match = int((v == 0).sum())
            low_var     = int(((v > 0) & (v < 30)).sum())
            high_var    = int((v >= 30).sum())

        unit_var_count = 0
        if "price_unit" in comparable.columns and "catalog_unit" in comparable.columns:
            u_call    = comparable["price_unit"].astype(str).str.strip().str.lower()
            u_catalog = comparable["catalog_unit"].astype(str).str.strip().str.lower()
            unit_var_count = int(
                ((u_call != u_catalog) & (u_call != "") & (u_catalog != "")
                 & (u_call != "nan") & (u_catalog != "nan")).sum()
            )

        p1, p2, p3, p4, p5 = st.columns(5)
        with p1:
            st.markdown(f"""
            <div class="kpi-card kpi-blue">
              <div class="kpi-lbl">Price-Comparable</div>
              <div class="kpi-val">{len(comparable):,}</div>
              <div class="kpi-note">Call &amp; catalog prices both present</div>
            </div>""", unsafe_allow_html=True)
        with p2:
            st.markdown(f"""
            <div class="kpi-card kpi-green">
              <div class="kpi-lbl">Exact Price Match</div>
              <div class="kpi-val">{exact_match:,}</div>
              <div class="kpi-note">0% variance</div>
            </div>""", unsafe_allow_html=True)
        with p3:
            st.markdown(f"""
            <div class="kpi-card kpi-orange">
              <div class="kpi-lbl">Variance &lt; 30%</div>
              <div class="kpi-val">{low_var:,}</div>
              <div class="kpi-note">Minor price discrepancy</div>
            </div>""", unsafe_allow_html=True)
        with p4:
            st.markdown(f"""
            <div class="kpi-card kpi-red">
              <div class="kpi-lbl">Variance ≥ 30%</div>
              <div class="kpi-val">{high_var:,}</div>
              <div class="kpi-note">Significant discrepancy</div>
            </div>""", unsafe_allow_html=True)
        with p5:
            st.markdown(f"""
            <div class="kpi-card kpi-amber">
              <div class="kpi-lbl">⚠ Unit Variance</div>
              <div class="kpi-val" style="color:#e3b341;">{unit_var_count:,}</div>
              <div class="kpi-note">Call unit ≠ catalog unit</div>
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        bucket = st.selectbox(
            "Filter by Variance Bucket",
            ["All", "Exact Price Match (0%)", "Variance 0<x<30%", "Variance ≥30%", "Unit Variance Only"],
            key="variance_bucket"
        )

        view = comparable.copy()
        if "percentage_discrepancy_initial_price" in view.columns:
            view["variance_pct"] = pd.to_numeric(view["percentage_discrepancy_initial_price"], errors="coerce")
            if bucket == "Exact Price Match (0%)":
                view = view[view["variance_pct"] == 0]
            elif bucket == "Variance 0<x<30%":
                view = view[(view["variance_pct"] > 0) & (view["variance_pct"] < 30)]
            elif bucket == "Variance ≥30%":
                view = view[view["variance_pct"] >= 30]
            elif bucket == "Unit Variance Only":
                if "price_unit" in view.columns and "catalog_unit" in view.columns:
                    u_c = view["price_unit"].astype(str).str.strip().str.lower()
                    u_k = view["catalog_unit"].astype(str).str.strip().str.lower()
                    view = view[
                        (u_c != u_k) & (u_c != "") & (u_k != "") & (u_c != "nan") & (u_k != "nan")
                    ]

        cols = [c for c in [
            "seller_glid", "seller_name", "call_link", "file_id",
            "product_name", "specs_from_call", "pc_item_id",
            "variant_name_matched", "specs_from_products",
            "initial_price", "price_unit", "catalog_price", "catalog_unit",
            "absolute_discrepancy_initial_price", "percentage_discrepancy_initial_price"
        ] if c in view.columns]

        display_df = view[cols].rename(columns={
            "product_name": "product_name_from_call",
            "variant_name_matched": "product_name_in_catalog",
            "initial_price": "price_from_call",
            "price_unit": "unit_call",
            "absolute_discrepancy_initial_price": "absolute_variance",
            "percentage_discrepancy_initial_price": "%Variance"
        })

        if "%Variance" in display_df.columns:
            display_df = display_df.sort_values(by="%Variance", ascending=False)

        if "unit_call" in display_df.columns and "catalog_unit" in display_df.columns:
            display_df["⚠ Unit Mismatch"] = (
                display_df["unit_call"].astype(str).str.strip().str.lower()
                != display_df["catalog_unit"].astype(str).str.strip().str.lower()
            ) & (
                display_df["unit_call"].astype(str).str.strip() != ""
            ) & (
                display_df["catalog_unit"].astype(str).str.strip() != ""
            )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "call_link":       st.column_config.LinkColumn("📞 Call", display_text="Open Link"),
                "price_from_call": st.column_config.NumberColumn("price_from_call", format="%.2f"),
                "catalog_price":   st.column_config.NumberColumn("catalog_price",   format="%.2f"),
                "pc_item_id":      st.column_config.TextColumn("pc_item_id"),
                "%Variance":       st.column_config.NumberColumn(
                                       "%Variance",
                                       help="% discrepancy between call and catalog price",
                                       format="%.0f%%"
                                   ),
                "⚠ Unit Mismatch": st.column_config.CheckboxColumn(
                                       "⚠ Unit Mismatch",
                                       help="Call unit differs from catalog unit",
                                   ),
            },
            height=520
        )
    else:
        st.info("💡 Price variance view is unavailable — `initial_price` and/or `catalog_price` columns are missing in the CSV.")


# ── TAB 3 — All Call Product Logs ─────────────────────────────────────────────
with tab3:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-icon sec-icon-orange">📋</div>
      <div>
        <p class="sec-title">All Call Product Logs</p>
        <p class="sec-sub">Search to drill into match justification, derivation logs and tied products for any record</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    search = st.text_input(
        "🔍 Search across product / query / pc_item_id / seller",
        value="",
        placeholder="Type to filter — details expand automatically for each result…"
    ).strip().lower()

    drill = df.copy()
    if search:
        hay_cols = [c for c in ["product_name", "Search Query", "pc_item_id",
                                 "seller_glid", "seller_name", "variant_name_matched"] if c in drill.columns]
        if hay_cols:
            mask = False
            for c in hay_cols:
                mask = mask | drill[c].astype(str).str.lower().str.contains(search, na=False)
            drill = drill[mask]

    st.caption(f"Showing **{len(drill):,}** records" + (" — detail cards shown below" if search else ""))

    base_cols_map = {
        "seller_glid": "seller_glid",
        "seller_name": "seller_name",
        "call_link": "call_link",
        "file_id": "file_id",
        "product_name": "product_name_from_call",
        "stock_status": "stock_status",
        "specs_from_call": "specs_from_call",
        "specs_from_products": "specs_from_products",
        "pc_item_id": "pc_item_id",
        "variant_name_matched": "product_name_in_catalog",
        "final_matched_count": "final_matched_count",
        "match_justification": "match_justification"
    }
    avail_cols    = [c for c in base_cols_map if c in drill.columns]
    display_drill = drill[avail_cols].rename(columns=base_cols_map)
    st.dataframe(
        display_drill, 
        use_container_width=True, 
        height=400, 
        hide_index=True,
        column_config={
            "call_link": st.column_config.LinkColumn("📞 Call", display_text="Open Link")
        }
    )

    if search and len(drill) > 0:
        st.markdown(
            f'<p style="font-size:0.75rem;font-weight:700;color:#58a6ff;text-transform:uppercase;'
            f'letter-spacing:0.09em;margin:1.25rem 0 0.6rem 0;">🔬 Detail view — {len(drill):,} matching record(s)</p>',
            unsafe_allow_html=True
        )

        display_limit = 50
        rows_to_show  = drill.reset_index(drop=True).head(display_limit)

        if len(drill) > display_limit:
            st.caption(f"Showing first {display_limit} of {len(drill):,} matches. Narrow your search to see fewer results.")

        for _, row in rows_to_show.iterrows():
            prod_name    = str(row.get("product_name", "") or "—")
            seller       = str(row.get("seller_name", "") or str(row.get("seller_glid", "") or "—"))
            stock        = str(row.get("stock_status", "") or "—")
            match_status = str(row.get("catalog_matching_status", "") or "—")

            tag_class = "tag-match" if match_status == "Match" else ("tag-tie" if match_status == "Tie" else "tag-nomatch")

            just = str(row.get("match_justification", "") or "")
            just_html = just if just and just.lower() not in ("nan", "") else "<em>No justification recorded</em>"

            clink = str(row.get("call_link", "") or "")
            link_html = f'<a href="{clink}" target="_blank" style="color:#58a6ff;text-decoration:none;">🔗 Open Call Record</a>' if clink else "—"

            logs = row.get("derivation_logs_parsed", None)
            if logs and isinstance(logs, list):
                items     = "".join(f"<li>{line}</li>" for line in logs)
                logs_html = f"<ol>{items}</ol>"
            else:
                raw = str(row.get("derivation_logs", "") or "")
                logs_html = raw if raw and raw.lower() not in ("nan", "") else "<em>No derivation logs recorded</em>"

            ties     = row.get("tied_products_items_parsed", None)
            has_ties = ties is not None and ties != [] and ties != {}
            pc_item  = str(row.get("pc_item_id", "") or "—")

            with st.expander(f"📦 {prod_name}  ·  {seller}  ·  {stock}", expanded=False):
                st.markdown(f'<div style="text-align:right; margin-bottom:-1.5rem;">{link_html}</div>', unsafe_allow_html=True)
                ex1, ex2 = st.columns(2)
                with ex1:
                    st.markdown(
                        f'<div class="log-label">📝 Match Justification</div>'
                        f'<div class="log-box">{just_html}</div>',
                        unsafe_allow_html=True
                    )
                with ex2:
                    st.markdown(
                        f'<div class="log-label">📊 Derivation Logs</div>'
                        f'<div class="log-box">{logs_html}</div>',
                        unsafe_allow_html=True
                    )
                st.markdown(
                    f'<div style="margin-top:0.6rem;font-size:0.8rem;color:#8b949e;">'
                    f'<span class="detail-tag {tag_class}">{match_status}</span>&nbsp;&nbsp;'
                    f'Catalog ID: <span style="color:#e6edf3;font-weight:600;">{pc_item}</span>'
                    f'</div>',
                    unsafe_allow_html=True
                )
                if has_ties:
                    st.markdown('<div class="log-label">🔗 Tied Products</div>', unsafe_allow_html=True)
                    st.json(ties)

    elif search and len(drill) == 0:
        st.info("No records matched your search. Try a different term.")

# ── TAB 4 — Actionable Summary (Sample) ───────────────────────────────────────
with tab4:
    st.markdown("""
    <div class="sec-header">
      <div class="sec-icon sec-icon-blue">🎯</div>
      <div>
        <p class="sec-title">Actionable Summary — High Priority Samples</p>
    </div>
    """, unsafe_allow_html=True)

    # Re-calculate all bucket stats and samples
    b1_df = df[(df["stock_status"] == "in stock") & (df["catalog_matching_status"] == "No Match")]
    b2_df = df[(df["stock_status"].isin(["out of stock", "not sold"])) & (df["catalog_matching_status"] == "Match")]
    b3_df = df[df["stock_status"].isin(["out of stock", "not sold"])]
    
    bucket_definitions = [
        {"name": "New Product Addition Opportunity", "df": b1_df, "note": "In Stock but No Product in Catalog", "color": "#58a6ff"},
        {"name": "Mark Out Of Stock", "df": b2_df, "note": "After Confirmation with Seller", "color": "#e3b341"},
        {"name": "Alternate Fulfillment Needed", "df": b3_df, "note": "Total Out of Stock & Not Sold cases", "color": "#bc8cff"},
    ]
    
    # Pricing buckets (only if comparable data exists)
    if {"initial_price", "catalog_price"}.issubset(set(df.columns)):
        comp_data = df[df["initial_price"].notna() & df["catalog_price"].notna() & df["is_catalog_matched"]].copy()
        if "percentage_discrepancy_initial_price" in comp_data.columns:
            comp_data["v_pct"] = pd.to_numeric(comp_data["percentage_discrepancy_initial_price"], errors="coerce")
            b4_df = comp_data[comp_data["v_pct"] == 0]
            b5_df = comp_data[(comp_data["v_pct"] > 0) & (comp_all["v_pct"] < 30)] if "comp_all" in globals() else comp_data[(comp_data["v_pct"] > 0) & (comp_data["v_pct"] < 30)]
            # Fix comp_all mistake - should be comp_data
            b5_df = comp_data[(comp_data["v_pct"] > 0) & (comp_data["v_pct"] < 30)]
            b6_df = comp_data[comp_data["v_pct"] >= 30]
            bucket_definitions.extend([
                {"name": "Exact Price Match", "df": b4_df, "note": "0% variance", "color": "#3fb950"},
                {"name": "Variance < 30%", "df": b5_df, "note": "Minor price discrepancy", "color": "#e3b341"},
                {"name": "Variance ≥ 30%", "df": b6_df, "note": "Significant discrepancy", "color": "#f85149"},
            ])
        if "price_unit" in comp_data.columns and "catalog_unit" in comp_data.columns:
            uc = comp_data["price_unit"].astype(str).str.strip().str.lower()
            uk = comp_data["catalog_unit"].astype(str).str.strip().str.lower()
            b7_df = comp_data[(uc != uk) & (uc != "") & (uk != "") & (uc != "nan") & (uk != "nan")]
            bucket_definitions.append({"name": "Unit Variance", "df": b7_df, "note": "Unit mismatch", "color": "#ff8c42"})

    if "summary_bucket" not in st.session_state:
        st.session_state["summary_bucket"] = "ALL SAMPLES"

    # Display Buttons as Clickable "KPI-like" Cards
    st.markdown('<div class="summary-cta-grid">', unsafe_allow_html=True)
    
    # 4 columns for the 7 buckets + Reset
    btn_cols = st.columns(4)
    
    # Prepare samples for "ALL" view
    all_summary_items = []
    for b in bucket_definitions:
        sdf = b["df"].head(5).copy()
        sdf["Category"] = b["name"]
        all_summary_items.append(sdf)
    all_df = pd.concat(all_summary_items) if all_summary_items else pd.DataFrame()

    # Reset button
    with btn_cols[0]:
        is_active = st.session_state["summary_bucket"] == "ALL SAMPLES"
        bg_col = "#13044f" if is_active else "#020733"
        border_top = "4px solid #58a6ff" if is_active else "4px solid #30363d"
        st.markdown(f'''<style>div.stButton > button[key="v4_btn_all"] {{ background-color: {bg_col} !important; border-top: {border_top} !important; }}</style>''', unsafe_allow_html=True)
        if st.button(f"ALL RECORDS\n\n{len(df):,}", key="v4_btn_all", use_container_width=True):
            st.session_state["summary_bucket"] = "ALL SAMPLES"
            st.rerun()

    # Dynamic buttons for each bucket
    for i, b in enumerate(bucket_definitions):
        c_idx = (i + 1) % 4
        with btn_cols[c_idx]:
            count = len(b["df"])
            is_active = st.session_state["summary_bucket"] == b["name"]
            bg_col = "#13044f" if is_active else "#020733"
            border_c = b["color"] if is_active else "#30363d"
            
            st.markdown(f'''<style>div.stButton > button[key="v4_btn_{i}"] {{ background-color: {bg_col} !important; border-top: 4px solid {border_c} !important; }}</style>''', unsafe_allow_html=True)
            
            # Label with just name and count (Note removed)
            button_label = f"{b['name'].upper()}\n\n{count:,}"
            if st.button(button_label, key=f"v4_btn_{i}", use_container_width=True):
                st.session_state["summary_bucket"] = b["name"]
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    # Filter data
    if st.session_state["summary_bucket"] == "ALL SAMPLES":
        display_raw = all_df
    else:
        # Match bucket name to definition
        matched = [b["df"] for b in bucket_definitions if b["name"] == st.session_state["summary_bucket"]]
        display_raw = matched[0].head(5) if matched else all_df

    if display_raw.empty:
        st.info("No records identified for the selected bucket.")
    else:
        # Final formatting and renaming for the audit table
        audit_df = display_raw.copy()
        if "Category" not in audit_df.columns:
            audit_df["Category"] = st.session_state["summary_bucket"]

        audit_df = audit_df.rename(columns={
            "product_name": "Product (Call)",
            "variant_name_matched": "Product (Catalog)",
            "initial_price": "Price (Call)",
            "catalog_price": "Price (Catalog)",
            "price_unit": "Unit (Call)",
            "catalog_unit": "Unit (Catalog)",
            "percentage_discrepancy_initial_price": "% Variance",
            "specs_from_call": "Specs from Call",
            "specs_from_products": "Specs in Product",
            "stock_status": "Stock Status",
            "catalog_matching_status": "Catalog Status"
        })

        show_cols = [c for c in [
            "Category", "seller_name", "call_link", "Product (Call)", "Specs from Call",
            "Stock Status", "Catalog Status", "Product (Catalog)", "Specs in Product",
            "Price (Call)", "Unit (Call)", "Price (Catalog)", "Unit (Catalog)", "% Variance"
        ] if c in audit_df.columns]

        st.dataframe(
            audit_df[show_cols],
            use_container_width=True,
            hide_index=True,
            column_config={
                "call_link": st.column_config.LinkColumn("📞 Call", display_text="Open Link"),
                "Price (Call)": st.column_config.NumberColumn(format="%.2f"),
                "Price (Catalog)": st.column_config.NumberColumn(format="%.2f"),
                "% Variance": st.column_config.NumberColumn(format="%.2f%%"),
                "Category": st.column_config.TextColumn(width="medium")
            },
            height=600
        )

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(
    '<div class="dash-footer">Seller Product Intelligence · Matchmaking Dashboard · Built for Senior Leadership</div>',
    unsafe_allow_html=True
)

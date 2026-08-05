import sys
import os
import math
from datetime import datetime

import streamlit as st

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from metrics.exact_match import exact_match
from metrics.token_match import token_match
from metrics.f1_score import calculate_f1_score
from metrics.bleu import calculate_bleu
from metrics.rouge import calculate_rouge_l
from metrics.edit_distance import calculate_edit_distance

# -----------------------------------------------------------------------------
# Page configuration
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="LLM Eval Lab",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# Custom CSS (beautiful, modern dark UI)
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

    :root {
        --bg: #0b1020;
        --panel: #141a30;
        --panel-2: #1a2140;
        --border: #262f52;
        --text: #e6e9f5;
        --muted: #9aa3c0;
        --accent: #6c5ce7;
        --accent-2: #00d4ff;
        --green: #22d47d;
        --amber: #ffb020;
        --red: #ff5d6c;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #0b1020 0%, #0e1530 50%, #0b1020 100%);
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 4rem;
        max-width: 1200px;
    }

    /* ---------- Hero ---------- */
    .hero {
        background: linear-gradient(120deg, rgba(108,92,231,0.18), rgba(0,212,255,0.12));
        border: 1px solid rgba(108,92,231,0.35);
        border-radius: 20px;
        padding: 2rem 2.4rem;
        margin-bottom: 1.6rem;
        position: relative;
        overflow: hidden;
    }
    .hero::before {
        content: "";
        position: absolute;
        top: -60px; right: -60px;
        width: 240px; height: 240px;
        background: radial-gradient(circle, rgba(0,212,255,0.25), transparent 70%);
    }
    .hero h1 {
        font-size: 2.2rem;
        font-weight: 800;
        color: var(--text);
        margin: 0 0 0.3rem 0;
        letter-spacing: -0.5px;
    }
    .hero h1 span {
        background: linear-gradient(90deg, var(--accent), var(--accent-2));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero p {
        color: var(--muted);
        font-size: 1.02rem;
        margin: 0;
        max-width: 720px;
        line-height: 1.5;
    }
    .badge {
        display: inline-block;
        background: rgba(34,212,125,0.15);
        color: var(--green);
        border: 1px solid rgba(34,212,125,0.4);
        border-radius: 999px;
        padding: 0.2rem 0.85rem;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 0.8rem;
    }

    /* ---------- Inputs ---------- */
    .input-card {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 1.2rem 1.3rem;
    }
    .input-card label {
        font-weight: 700;
        font-size: 0.9rem;
        color: var(--text);
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.4rem;
        display: block;
    }
    .input-card .hint {
        color: var(--muted);
        font-size: 0.8rem;
        margin-bottom: 0.5rem;
    }

    .stTextArea textarea,
    .stTextInput input {
        background: var(--panel-2) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        color: var(--text) !important;
        font-size: 1rem !important;
    }
    .stTextArea textarea:focus,
    .stTextInput input:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 3px rgba(108,92,231,0.25) !important;
    }

    .stButton > button {
        background: linear-gradient(90deg, var(--accent), var(--accent-2)) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        padding: 0.65rem 1.6rem !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 6px 20px rgba(108,92,231,0.35) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 26px rgba(0,212,255,0.4) !important;
    }

    /* ---------- Metric cards ---------- */
    .metric-card {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 1.1rem 1.2rem;
        height: 100%;
        transition: all 0.2s ease;
        position: relative;
        overflow: hidden;
    }
    .metric-card:hover {
        transform: translateY(-3px);
        border-color: rgba(108,92,231,0.6);
        box-shadow: 0 8px 24px rgba(0,0,0,0.35);
    }
    .metric-card .m-name {
        font-size: 0.75rem;
        font-weight: 700;
        color: var(--muted);
        text-transform: uppercase;
        letter-spacing: 0.09em;
    }
    .metric-card .m-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2rem;
        font-weight: 700;
        color: var(--text);
        margin: 0.35rem 0 0.45rem 0;
        line-height: 1;
    }
    .metric-card .m-bar {
        height: 8px;
        border-radius: 999px;
        background: var(--panel-2);
        overflow: hidden;
        margin-bottom: 0.5rem;
    }
    .metric-card .m-bar > div {
        height: 100%;
        border-radius: 999px;
        transition: width 0.6s ease;
    }
    .metric-card .m-desc {
        font-size: 0.78rem;
        color: var(--muted);
    }
    .metric-card .m-tag {
        position: absolute;
        top: 1rem; right: 1rem;
        font-size: 0.68rem;
        font-weight: 700;
        padding: 0.15rem 0.55rem;
        border-radius: 999px;
        letter-spacing: 0.03em;
    }

    .tag-good  { background: rgba(34,212,125,0.15); color: var(--green); border: 1px solid rgba(34,212,125,0.4); }
    .tag-mid   { background: rgba(255,176,32,0.15);  color: var(--amber); border: 1px solid rgba(255,176,32,0.4);  }
    .tag-bad   { background: rgba(255,93,108,0.15);  color: var(--red);   border: 1px solid rgba(255,93,108,0.4);  }
    .tag-info  { background: rgba(108,92,231,0.15);  color: var(--accent); border: 1px solid rgba(108,92,231,0.4); }
    .tag-heat  { background: rgba(0,212,255,0.15);   color: var(--accent-2); border: 1px solid rgba(0,212,255,0.4); }

    /* ---------- Sections ---------- */
    .section-title {
        font-size: 1.15rem;
        font-weight: 800;
        color: var(--text);
        margin: 1.6rem 0 0.9rem 0;
        letter-spacing: -0.3px;
    }
    .section-title span {
        color: var(--accent-2);
    }

    /* ---------- Expanders ---------- */
    .stExpander {
        background: var(--panel) !important;
        border: 1px solid var(--border) !important;
        border-radius: 14px !important;
    }
    .stExpander summary {
        color: var(--text) !important;
        font-weight: 600;
    }

    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"] {
        background: var(--panel);
        border-right: 1px solid var(--border);
    }
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: var(--text);
    }

    .sidebar-head {
        font-size: 1.35rem;
        font-weight: 800;
        background: linear-gradient(90deg, var(--accent), var(--accent-2));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .sidebar-sub {
        color: var(--muted);
        font-size: 0.82rem;
        margin-bottom: 1rem;
    }

    .theory-item {
        background: var(--panel-2);
        border: 1px solid var(--border);
        border-left: 3px solid var(--accent);
        border-radius: 10px;
        padding: 0.7rem 0.9rem;
        margin-bottom: 0.6rem;
        font-size: 0.85rem;
        color: var(--text);
        line-height: 1.45;
    }
    .theory-item b {
        color: var(--accent-2);
    }

    /* ---------- Callout / insight ---------- */
    .insight {
        background: rgba(108,92,231,0.1);
        border: 1px solid rgba(108,92,231,0.35);
        border-left: 4px solid var(--accent);
        border-radius: 12px;
        padding: 1rem 1.2rem;
        color: var(--text);
        font-size: 0.95rem;
        line-height: 1.6;
        margin-top: 1rem;
    }
    .insight b { color: var(--accent-2); }

    .verdict-good { color: var(--green); font-weight: 700; }
    .verdict-mid  { color: var(--amber); font-weight: 700; }
    .verdict-bad  { color: var(--red);   font-weight: 700; }

    .metric-pill {
        display: inline-block;
        background: var(--panel-2);
        border: 1px solid var(--border);
        border-radius: 999px;
        padding: 0.3rem 0.9rem;
        margin: 0.2rem 0.3rem 0.2rem 0;
        font-size: 0.8rem;
        color: var(--text);
        cursor: pointer;
    }

    .footer {
        margin-top: 3rem;
        text-align: center;
        color: var(--muted);
        font-size: 0.8rem;
        border-top: 1px solid var(--border);
        padding-top: 1.4rem;
    }
    .footer a { color: var(--accent-2); text-decoration: none; }

    hr.sep { border: none; border-top: 1px solid var(--border); margin: 1.6rem 0; }

    div[data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
    }

    /* tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 6px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 8px 18px;
        color: var(--muted);
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, var(--accent), var(--accent-2));
        color: #fff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Metric metadata
# -----------------------------------------------------------------------------
METRIC_INFO = {
    "exact_match": {
        "name": "Exact Match",
        "icon": "🎯",
        "desc": "Is the prediction 100% identical (case & spaces ignored)?",
        "tag": "Strict",
    },
    "token_match": {
        "name": "Token Match",
        "icon": "🧩",
        "desc": "Jaccard overlap of unique words. Handles word-order.",
        "tag": "Words",
    },
    "f1_score": {
        "name": "F1 Score",
        "icon": "⚖️",
        "desc": "Harmonic mean of token Precision & Recall.",
        "tag": "Balanced",
    },
    "bleu": {
        "name": "BLEU",
        "icon": "🔤",
        "desc": "N-gram precision up to 4-grams, with brevity penalty.",
        "tag": "Translation",
    },
    "rouge_l": {
        "name": "ROUGE-L",
        "icon": "📝",
        "desc": "Longest Common Subsequence. Recall-friendly for summaries.",
        "tag": "Summary",
    },
    "edit_distance": {
        "name": "Edit Distance",
        "icon": "✂️",
        "desc": "Chars to insert / delete / substitute (lower is better).",
        "tag": "Fuzzy",
    },
}

SCENARIOS = {
    "🎯 Perfect Match": {
        "prediction": "Jane is the CEO.",
        "reference": "Jane is the CEO.",
        "hint": "All metrics should score high. Exact Match = 1.",
    },
    "🔀 Word Order Swapped": {
        "prediction": "The CEO is Jane.",
        "reference": "Jane is the CEO.",
        "hint": "Exact Match fails, Token Match shines — it ignores word order.",
    },
    "💬 Hallucination / Yapping": {
        "prediction": "Jane is the CEO and she is very cool and likes pizza.",
        "reference": "Jane is the CEO.",
        "hint": "Extra tokens crush Precision & F1. BLEU drops to 0.",
    },
    "📉 Missing Information": {
        "prediction": "Jane",
        "reference": "Jane is the CEO of the company.",
        "hint": "Missing words hurt Recall, F1 and ROUGE-L. BLEU penalizes brevity.",
    },
    "🧠 Synonyms (Semantics)": {
        "prediction": "Jane is the Chief Executive Officer.",
        "reference": "Jane is the CEO.",
        "hint": "Traditional metrics fail here! Same meaning, different words. Only LLM-as-a-Judge solves this.",
    },
}


def score_color(score):
    """Return (hex color, tag class, label) for a 0-1 score."""
    if score >= 0.8:
        return "#22d47d", "tag-good", "Excellent"
    if score >= 0.55:
        return "#ffb020", "tag-mid", "Good"
    if score >= 0.3:
        return "#ffb020", "tag-mid", "Weak"
    return "#ff5d6c", "tag-bad", "Poor"


def metric_card_html(name, value, score01, tag, tag_class, color, desc):
    pct = max(0.0, min(1.0, score01)) * 100
    return f"""
    <div class="metric-card">
        <span class="m-tag {tag_class}">{tag}</span>
        <div class="m-name">{name}</div>
        <div class="m-value">{value}</div>
        <div class="m-bar"><div style="width:{pct:.1f}%; background:{color};"></div></div>
        <div class="m-desc">{desc}</div>
    </div>
    """


def format_value(metric_id, raw):
    if metric_id == "exact_match":
        return f"{raw:.0f}" + ("  ✓" if raw else "  ✗")
    if metric_id == "edit_distance":
        return f"{raw:.0f}"
    return f"{raw:.3f}"


def score01_value(metric_id, raw):
    if metric_id == "edit_distance":
        return raw
    return raw


def color_bar(metric_id, raw):
    if metric_id == "edit_distance":
        # lower is better
        if raw <= 3:
            return "#22d47d"
        if raw <= 10:
            return "#ffb020"
        return "#ff5d6c"
    return score_color(raw)[0]


# -----------------------------------------------------------------------------
# Session state
# -----------------------------------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []


def run_metrics(prediction, reference):
    return {
        "exact_match": exact_match(prediction, reference),
        "token_match": token_match(prediction, reference),
        "f1_score": calculate_f1_score(prediction, reference),
        "bleu": calculate_bleu(prediction, reference),
        "rouge_l": calculate_rouge_l(prediction, reference),
        "edit_distance": calculate_edit_distance(prediction, reference),
    }


def insight_text(results, prediction, reference):
    lines = []
    em = results["exact_match"]
    tm = results["token_match"]
    f1 = results["f1_score"]
    bleu = results["bleu"]
    rouge = results["rouge_l"]
    ed = results["edit_distance"]

    if em == 1:
        lines.append("✅ <b>Perfect match!</b> Every metric is maximized — this is the ideal output.")
    else:
        lines.append("❌ <b>Not an exact match.</b> Let's see which metric is most forgiving…")

    if tm > 0.7 and f1 > 0.7:
        lines.append("🧩 <b>High token overlap</b> (F1 & Token Match): you captured the key words, but phrasing differs.")
    elif tm > 0.3:
        lines.append("🧩 <b>Partial token overlap:</b> some key words match, others don't.")
    else:
        lines.append("🧩 <b>Low token overlap:</b> few shared words — possibly synonyms or hallucinated content.")

    if f1 > 0.5:
        lines.append("⚖️ <b>F1 is decent</b>, meaning Precision & Recall are roughly balanced.")
    else:
        lines.append("⚖️ <b>Low F1</b>: either too much extra text (yapping) or too little (under-answering).")

    if bleu == 0:
        lines.append("🔤 <b>BLEU = 0</b>: no exact n-gram matches — word choice/order differs from the reference.")
    elif bleu < 0.5:
        lines.append("🔤 <b>Low BLEU:</b> phrasing is fairly different even if meaning is similar.")

    if rouge > 0.6:
        lines.append("📝 <b>Strong ROUGE-L</b>: the prediction preserves the core sequence of ideas.")
    elif rouge > 0.3:
        lines.append("📝 <b>Moderate ROUGE-L:</b> some key information is retained, some is missing.")

    if ed <= 2:
        lines.append("✂️ <b>Edit distance is tiny</b> — nearly identical text, just a couple of characters off.")
    elif ed > 15:
        lines.append(f"✂️ <b>Edit distance = {ed}</b> — the two texts are very different character-by-character.")

    if tm < 0.4 and bleu == 0 and f1 < 0.4:
        lines.append("🧠 <b>Insight:</b> these are traditional metrics — they punish meaning-preserving rewrites "
                     "(synonyms). For semantic similarity, you'd need embedding-based metrics or an LLM-as-a-Judge.")

    return "<br>".join(lines)


# -----------------------------------------------------------------------------
# SIDEBAR
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="sidebar-head">🎯 LLM Eval Lab</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">Hands-on evaluation of LLM output quality</div>', unsafe_allow_html=True)

    st.markdown("#### 📚 The Metrics")
    for key, info in METRIC_INFO.items():
        st.markdown(
            f'<div class="theory-item"><b>{info["icon"]} {info["name"]}</b> — {info["desc"]}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("#### 🧭 How to use")
    st.markdown(
        """
        1. Type (or pick a scenario) a **Prediction** and a **Reference**.
        2. Click **⚡ Evaluate**.
        3. Read the color-coded scores and the insight panel.
        4. Try the same text across scenarios to feel how each metric behaves.
        """
    )

    st.markdown(
        "<div style='margin-top:1rem;color:#9aa3c0;font-size:0.75rem;'>"
        "Built on Streamlit · Metrics implemented from scratch in pure Python.</div>",
        unsafe_allow_html=True,
    )

# -----------------------------------------------------------------------------
# HERO
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <span class="badge">⚡ From-scratch NLP metrics</span>
        <h1>LLM <span>Evaluation</span> Lab</h1>
        <p>
        Compare any LLM-generated answer against a reference using six classic metrics —
        <b>Exact Match</b>, <b>Token Match</b>, <b>F1</b>, <b>BLEU</b>, <b>ROUGE-L</b> and
        <b>Edit Distance</b>. See exactly where the model succeeds and fails.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# MAIN INPUT
# -----------------------------------------------------------------------------
st.markdown('<div class="section-title">🎛️ <span>Playground</span></div>', unsafe_allow_html=True)

col_sel, col_btn = st.columns([3, 1])
with col_sel:
    scenario = st.selectbox("Try a ready-made scenario", list(SCENARIOS.keys()))

input_col1, input_col2 = st.columns(2)

with input_col1:
    with st.container(border=True):
        st.markdown('<div class="input-card"><label>🤖 Model Prediction</label>'
                    '<div class="hint">What the LLM actually answered</div></div>', unsafe_allow_html=True)
        prediction = st.text_area(
            "prediction", value=SCENARIOS[scenario]["prediction"], height=120,
            label_visibility="collapsed", key="pred_area",
        )

with input_col2:
    with st.container(border=True):
        st.markdown('<div class="input-card"><label>🎯 Reference (Ground Truth)</label>'
                    '<div class="hint">The ideal / expected answer</div></div>', unsafe_allow_html=True)
        reference = st.text_area(
            "reference", value=SCENARIOS[scenario]["reference"], height=120,
            label_visibility="collapsed", key="ref_area",
        )

st.markdown(f'<div style="color:#9aa3c0;font-size:0.85rem;margin-top:-0.4rem;">💡 {SCENARIOS[scenario]["hint"]}</div>',
            unsafe_allow_html=True)

run_col1, run_col2 = st.columns([1, 3])
with run_col1:
    evaluate = st.button("⚡ Evaluate", width="stretch", type="primary")
with run_col2:
    clear = st.button("🧹 Clear History", width="content")

if clear:
    st.session_state.history = []

# -----------------------------------------------------------------------------
# EVALUATION
# -----------------------------------------------------------------------------
if evaluate and prediction.strip() and reference.strip():
    results = run_metrics(prediction, reference)

    # save history
    st.session_state.history.insert(
        0,
        {
            "time": datetime.now().strftime("%H:%M:%S"),
            "prediction": prediction,
            "reference": reference,
            **results,
        },
    )
    st.session_state.history = st.session_state.history[:20]

    st.markdown('<hr class="sep">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📊 <span>Results</span></div>', unsafe_allow_html=True)

    # ---- summary row ----
    avg = sum(
        [results["exact_match"], results["token_match"], results["f1_score"],
         results["bleu"], results["rouge_l"]]
    ) / 5
    best_metric = max(
        [(m, METRIC_INFO[m]["name"]) for m in ["token_match", "f1_score", "rouge_l"]],
        key=lambda x: results[x[0]],
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("🎯 Exact Match", f"{results['exact_match']:.0f}/1")
    m2.metric("⚖️ F1 Score", f"{results['f1_score']:.3f}")
    m3.metric("🔤 BLEU", f"{results['bleu']:.3f}")
    m4.metric("✂️ Edit Distance", f"{results['edit_distance']}", help="Lower is better")

    st.markdown('<div class="section-title">🏆 <span>Metric Breakdown</span></div>', unsafe_allow_html=True)

    row1 = st.columns(3)
    row2 = st.columns(3)

    order = [
        ("exact_match", row1[0]),
        ("token_match", row1[1]),
        ("f1_score", row1[2]),
        ("bleu", row2[0]),
        ("rouge_l", row2[1]),
        ("edit_distance", row2[2]),
    ]

    for metric_id, col in order:
        info = METRIC_INFO[metric_id]
        raw = results[metric_id]
        value = format_value(metric_id, raw)
        tag = info["tag"]
        if metric_id == "edit_distance":
            color = color_bar(metric_id, raw)
            tag_class = "tag-heat"
            score01 = max(0.0, 1.0 - raw / 40.0)
            tag = "Lower = better"
        else:
            color, tag_class, _ = score_color(raw)
            score01 = raw
        with col:
            st.markdown(
                metric_card_html(info["name"], value, score01, tag, tag_class, color, info["desc"]),
                unsafe_allow_html=True,
            )

    # ---- insight panel ----
    st.markdown('<div class="section-title">🧠 <span>Interpretation</span></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="insight">{insight_text(results, prediction, reference)}</div>',
                unsafe_allow_html=True)

    # ---- verdict ----
    verdict = "Strong output — the model captured the core meaning." if avg >= 0.7 else (
        "Moderate output — some key information is missing or extra." if avg >= 0.4 else
        "Weak overlap — the model likely did not understand the task."
    )
    v_class = "verdict-good" if avg >= 0.7 else ("verdict-mid" if avg >= 0.4 else "verdict-bad")
    st.markdown(
        f'<div style="margin-top:1rem;font-size:1.05rem;">'
        f'<span class="{v_class}">Overall: {verdict}</span>'
        f' <span style="color:#9aa3c0;">(avg of 5 overlap metrics = {avg:.3f})</span></div>',
        unsafe_allow_html=True,
    )

elif evaluate and (not prediction.strip() or not reference.strip()):
    st.warning("Please fill in both the Prediction and Reference before evaluating.")

# -----------------------------------------------------------------------------
# HISTORY
# -----------------------------------------------------------------------------
if st.session_state.history:
    st.markdown('<div class="section-title">🕘 <span>Recent Evaluations</span></div>', unsafe_allow_html=True)
    import pandas as pd

    df = pd.DataFrame(st.session_state.history)
    df = df.rename(
        columns={
            "time": "Time",
            "prediction": "Prediction",
            "reference": "Reference",
            "exact_match": "EM",
            "token_match": "Token",
            "f1_score": "F1",
            "bleu": "BLEU",
            "rouge_l": "ROUGE-L",
            "edit_distance": "EditDist",
        }
    )
    st.dataframe(
        df[["Time", "Prediction", "Reference", "EM", "Token", "F1", "BLEU", "ROUGE-L", "EditDist"]],
        width="stretch",
        hide_index=True,
        height=min(80 + 35 * len(df), 420),
    )

# -----------------------------------------------------------------------------
# COMPARISON GUIDE
# -----------------------------------------------------------------------------
st.markdown('<hr class="sep">', unsafe_allow_html=True)
st.markdown('<div class="section-title">📖 <span>When to use each metric</span></div>', unsafe_allow_html=True)

tab_em, tab_tm, tab_f1, tab_bleu, tab_rouge, tab_ed = st.tabs(
    ["🎯 Exact Match", "🧩 Token Match", "⚖️ F1", "🔤 BLEU", "📝 ROUGE-L", "✂️ Edit Distance"]
)

with tab_em:
    st.markdown(
        """
        **Best for:** Multiple-choice questions, classification (`Yes`/`No`), strict JSON/structured extraction.

        - Extremely fast and 100% objective.
        - **Brittle:** *"It is raining"* vs *"It's raining"* scores 0 despite meaning the same thing.
        - Modern LLM chatbots rarely pass — one extra space or a missing period fails it.
        """
    )
with tab_tm:
    st.markdown(
        """
        **Best for:** Quick sanity checks on word overlap; ordering doesn't matter.

        - *"Jane is CEO"* and *"CEO is Jane"* score perfectly.
        - **Blind to synonyms** — *"CEO"* vs *"Chief Executive"* is penalized.
        - Ignores grammar entirely (a bag of words).
        """
    )
with tab_f1:
    st.markdown(
        """
        **Best for:** Fact extraction and short-form question answering.

        - **Precision** punishes hallucination / rambling; **Recall** punishes missing facts.
        - `F1 = 2·P·R / (P + R)` — the industry-standard balance for QA.
        """
    )
with tab_bleu:
    st.markdown(
        """
        **Best for:** Machine Translation pipelines and research baselines.

        - Modified n-gram precision (up to 4-grams) + **brevity penalty**.
        - A short, safe answer can't cheat the score.
        - Poorly correlated with human judgment for modern chatbots — prefers exact phrasing over meaning.
        """
    )
with tab_rouge:
    st.markdown(
        """
        **Best for:** Text Summarization and RAG answer quality.

        - Recall-focused via **Longest Common Subsequence** (word order matters, gaps allowed).
        - Catches when a summary/RAG answer misses key content from the source.
        """
    )
with tab_ed:
    st.markdown(
        """
        **Best for:** Code generation (syntax fixes) and spelling-correction models.

        - Counts insertions + deletions + substitutions at the **character** level.
        - **Lower is better.** `Kitten → Sitting` = 3.
        - Very strict — a fluent rewrite gets a huge distance even if meaning is identical.
        """
    )

# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="footer">
        LLM Evaluation Lab · Phase 1: Python-based metrics — implemented from scratch, no external NLP libraries.<br>
        Next phases: <b>Embedding similarity</b> and <b>LLM-as-a-Judge</b>.
    </div>
    """,
    unsafe_allow_html=True,
)

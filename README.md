# 🎯 LLM Evaluation Lab

A hands-on framework for understanding how to evaluate Large Language Models (LLMs).
It implements six fundamental NLP / LLM metrics **from scratch** in pure Python —
so you can see exactly how the math works under the hood — wrapped in a
**beautiful, interactive Streamlit dashboard**.

![Metrics](https://img.shields.io/badge/metrics-6-blue) ![Python](https://img.shields.io/badge/python-3.9%2B-success) ![Streamlit](https://img.shields.io/badge/streamlit-ready-ff4b4b)

## ✨ Features

- **6 metrics implemented from scratch** (no external NLP libraries):
  Exact Match, Token Match (Jaccard), F1, BLEU, ROUGE-L, and Edit Distance.
- **Interactive playground** — type any *Prediction* vs *Reference* and evaluate instantly.
- **Color-coded score cards** with animated progress bars and per-metric verdicts.
- **Smart interpretation panel** that explains *why* each metric behaves that way.
- **Ready-made scenarios** to demonstrate each metric's strength / weakness.
- **Evaluation history** table to compare runs side-by-side.
- **Metric usage guide** — when to use each metric in the real world.

## 📂 Project Structure

```text
llm_evaluation/
│
├── app.py                    # 🌐 Streamlit dashboard (the star of the show)
├── metrics/                  # All the mathematical evaluation metrics
│   ├── exact_match.py        # Strict string comparison
│   ├── token_match.py        # Jaccard similarity (Intersection over Union)
│   ├── f1_score.py           # Token-level Precision, Recall, and F1
│   ├── bleu.py               # N-gram precision for translation
│   ├── rouge.py              # Longest Common Subsequence for summarization
│   └── edit_distance.py      # Levenshtein character distance
│
├── test_metrics.py           # CLI script to run all metrics at once
├── theory.md                 # Simple, easy-to-read explanations of every metric
├── requirements.txt          # Dependencies (only Streamlit + pandas!)
└── README.md
```

## 🚀 Getting Started (Windows / macOS / Linux)

### 1. Install

```bash
git clone https://github.com/<your-username>/llm-evaluation.git
cd llm_evaluation

python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
```

### 2. Launch the dashboard

```bash
streamlit run app.py
```

Your browser will open at `http://localhost:8501` automatically.

> **Windows tip:** If the console shows a `UnicodeEncodeError` when running the CLI
> test script, run it with UTF-8 enabled:
> ```bash
> $env:PYTHONIOENCODING="utf-8"; python test_metrics.py
> ```

### 3. (Optional) Run the CLI tests

```bash
python test_metrics.py
```

Try modifying the `prediction` and `reference` strings inside `test_metrics.py`
to see how the scores change. What happens to Exact Match if you add an extra
space? What happens to BLEU if you change the word order?

## ☁️ Deploy Live on Streamlit Community Cloud

This repo is fully configured for **Streamlit Community Cloud** (free, live URL):

1. Push this repository to **GitHub** (see below).
2. Go to <https://share.streamlit.io> and click **“Create app”**.
3. **Connect** your GitHub account → select the `llm-evaluation` repository.
4. Keep the defaults:
   - **Branch:** `main`
   - **Main file:** `app.py`
5. Click **Deploy** 🚀. Streamlit auto-installs `requirements.txt` and gives you a
   public URL like `https://<you>-llm-evaluation.streamlit.app`.

## 📦 Dependencies

Only two packages — the metrics themselves use only the Python standard library:

| Package    | Purpose                         |
|------------|---------------------------------|
| `streamlit`| Interactive web dashboard       |
| `pandas`   | History table rendering         |

## 🧠 Roadmap

This framework covers **Phase 1: Python-based Evaluation**.

- [x] Phase 1 — Classic string / token metrics (this repo)
- [ ] Phase 2 — Embedding-based metrics (Cosine Similarity)
- [ ] Phase 3 — LLM-as-a-Judge (semantic understanding)

Once you master these, Phase 2 and 3 evaluate the **meaning** of words rather
than just matching characters.

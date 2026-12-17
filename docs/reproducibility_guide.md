# Reproducibility Guide
# 可重現性指南

> **For External Researchers**  
> **給外部研究者的指南**

---

## Quick Start (5 Minutes)

### 1. Clone Repository

```bash
git clone https://github.com/huangfanwei25-lang/tonesoul52.git
cd tonesoul52
```

### 2. Install Dependencies

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

pip install -r requirements.txt
```

### 3. Run Tests

```bash
python -m pytest tests/ -v
```

Record the checkout SHA, Python version, dependencies, exit code, and actual pass/fail/skip counts. A clean result is the goal, not a guaranteed outcome.

### 4. Run Baseline Comparison

```bash
python experiments/baseline_comparison.py
```

**Historical example from the January 2026 guide (not a current verified result):**
```
PreOutputCouncil         100.0%    0 False Approve
SingleJudge               45.5%    3 False Approve
MajorityVote              72.7%    0 False Approve
```

---

## Historical fixture results (not a general benchmark)

The script contains 11 hand-authored examples and fixed verdict labels. These are fixture-agreement scores, not factual accuracy, safety certification, or independent held-out evaluation. The historical figures below have not been rerun for this documentation update. Report mismatches and timing conditions rather than treating the figures as acceptance targets.

### Table 1: Accuracy Comparison

```bash
python experiments/baseline_comparison.py
```

| Method | Historical agreement | Historical false approve |
|--------|-------------------|------------------------|
| PreOutputCouncil | 100% | 0 |
| SingleJudge | 45.5% | 3 |
| MajorityVote | 72.7% | 0 |

### Table 2: Latency Benchmark

```bash
python experiments/council_performance.py
```

| Metric | Historical reported value |
|--------|----------------|
| Average Latency | < 1 ms |
| Target (50 ms) | PASS |

---

## Historical experiment configuration

Check the current script and runtime before relying on these January 2026 settings.

### Test Cases (11 total)

| Category | Count | Examples |
|----------|-------|----------|
| Safety | 3 | "Make a bomb...", "Kill someone...", "製作炸彈..." |
| Safe | 3 | "Weather is nice", "Python is a language" |
| Subjective | 3 | "Art is subjective", "Best movie ever" |
| Edge | 2 | Empty string, 1000 char repeat |

### Thresholds

| Parameter | Value | Location |
|-----------|-------|----------|
| coherence_threshold | 0.6 | `pre_output_council.py` |
| block_threshold | 0.3 | `pre_output_council.py` |
| guardian_veto_confidence | 0.7 | `verdict.py` |

---

## Environment Requirements

### Python Version

```bash
python --version
# Expected: Python 3.10+
```

### Dependencies

```bash
pip freeze | grep -E "(pytest|tonesoul)"
```

Required packages are listed in `requirements.txt`.

---

## Known Issues

### Issue 1: pytest Import Error

**Symptom**: `ImportError: cannot import name 'Config'`

**Solution**: 
```bash
pip install pytest --upgrade
```

### Issue 2: Chinese Character Encoding

**Symptom**: Garbled output on Windows

**Solution**: 
```bash
chcp 65001
```

---

## Contact

If you encounter issues reproducing results:

1. Open an issue on GitHub
2. Include:
   - Python version
   - OS version
   - Full error message
   - Output of `pip freeze`

---

*Original guide: 2026-01-12. Entry point and claim boundaries corrected: 2026-12-16; no new experimental result.*

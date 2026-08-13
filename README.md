# CLOUD TRUST SCORE CALCULATOR (CTSC)

## Overview

Cloud Trust Score Calculator (CTSC) is a quantitative multi-cloud trust evaluation framework designed to assess cloud vendors using a weighted security governance architecture.

The framework evaluates 100 cloud security, governance, reliability, and compliance metrics and converts them into a normalized Trust Score (0–10).

The system follows a fail-closed security philosophy:

> If any mandatory security metric fails, the final trust score becomes ZERO.

The project is designed for:

* enterprise cloud governance,
* multi-cloud risk analysis,
* security research,
* audit defensibility,
* compliance evaluation,
* scientific reproducibility.

---

# Features

* 100-metric cloud trust evaluation framework
* Weighted trust score computation
* Fail-closed security enforcement
* Multi-cloud vendor comparison
* Vendor-specific forensic audit reports
* Consolidated trust score reporting
* Deterministic research-oriented architecture
* Extensible design for future telemetry integration

---

# Supported Cloud Vendors

* CSP-Profile-A
* CSP-Profile-B
* CSP-Profile-C
* CSP-Profile-D

---

# Security Standards Alignment

The framework aligns conceptually with:

* NIST Cybersecurity Framework (CSF)
* ISO/IEC 27001
* CSA Cloud Controls Matrix (CCM)
* Zero-Trust Architecture

---

# Project Architecture

```text
ctsc/
│
├── ctsc/
│   ├── __init__.py
│   ├── config.py
│   ├── metrics.py
│   ├── simulation.py
│   ├── engine.py
│   └── reporting.py
│
├── examples/
│   ├── example_usage.py
│   └── run_trust_score_calculator.py
│
├── tests/
│
├── README.md
├── ALGORITHM.md
├── pyproject.toml
├── requirements.txt
└── .gitignore
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/krishangithub/ctsc.git
```

---

## 2. Enter Project Directory

```bash
cd ctsc
```

---

## 3. Create Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Install Package in Editable Mode

```bash
pip install -e .
```

Editable mode allows live development without reinstalling the package repeatedly.

---

# Running the Project

---

# Minimal Example

Run:

```bash
python examples/example_usage.py
```

Expected output:

```python
dict_keys(['CSP-Profile-A', 'CSP-Profile-B', 'CSP-Profile-C', 'CSP-Profile-D'])
```

---

# Full Trust Evaluation Pipeline

Run:

```bash
python examples/run_trust_score_calculator.py
```

This executes the complete pipeline:

1. Initialize metrics
2. Simulate reliability
3. Compute trust scores
4. Generate audit reports
5. Print consolidated results

---

# Generated Output Files

Running the full pipeline generates:

```text
csp-profile-a_trust_audit.txt
csp-profile-b_trust_audit.txt
csp-profile-c_trust_audit.txt
csp-profile-d_cloud_trust_audit.txt
```

Each file contains:

* metric evaluation tables,
* weighted scores,
* final trust score,
* compliance status,
* security classification.

---

# Core System Components

---

# 1. Configuration Layer (`config.py`)

Defines:

* total metrics,
* mandatory controls,
* scoring scale,
* vendors,
* simulation parameters.

---

# 2. Metric Registry Engine (`metrics.py`)

Defines:

* all 100 cloud trust metrics,
* metric initialization framework,
* metric priority assignment.

---

# 3. Simulation Engine (`simulation.py`)

Simulates:

* metric reliability,
* security evidence,
* operational trust indicators.

Mandatory metrics always receive 100% success.

Optional metrics receive stochastic reliability scores.

---

# 4. Trust Score Computation Engine (`engine.py`)

Calculates:

* weighted metric scores,
* normalized trust scores,
* fail-closed enforcement.

Weighted score formula:

weighted_score = priority × success_percentage

Final trust score formula:

final_trust_score =
((Σ weighted_scores / Σ priorities) × TRUST_SCORE_SCALE) / 100

---

# 5. Reporting Engine (`reporting.py`)

Generates:

* forensic audit reports,
* consolidated trust summaries,
* security classification verdicts.

---

# Fail-Closed Security Principle

Critical mandatory metrics are enforced strictly.

If any mandatory metric fails:

Final Trust Score = 0

This prevents optional strengths from masking critical security weaknesses.

---

# Security Classification Levels

| Trust Score | Classification |
| ----------- | -------------- |
| > 9         | VERY HIGH      |
| > 8         | HIGH           |
| > 7         | MODERATE       |
| < 7         | LOW            |

---

# Future Enhancements

Planned future integrations include:

* Real cloud telemetry APIs
* CVE vulnerability intelligence
* SLA uptime monitoring
* Compliance dataset ingestion
* AI-assisted evidence synthesis
* Continuous trust monitoring
* Real-time governance validation

---

# Intended Audience

* CISOs
* Security Architects
* Cloud Governance Teams
* Compliance Auditors
* Government Risk Assessors
* Academic Researchers

---

# Author

Krishan Kumar

---

# License

Research and educational use.

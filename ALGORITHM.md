# CLOUD TRUST ASSESSMENT SCORE CALCULATOR — ALGORITHM

---

# Step 1 — Start System

Initialize execution of the Cloud Trust Assessment score Engine.

---

# Step 2 — Load Global Configuration

Load:

* total metrics,
* mandatory metrics,
* simulation parameters,
* trust score scale,
* supported cloud vendors.

---

# Step 3 — Initialize Vendor Metric Registries

For each cloud vendor:

Create an independent metric registry containing:

* priority value,
* success percentage,
* weighted score,
* mandatory status.

---

# Step 4 — Assign Metric Priorities

Assign descending priority values:

100 → 1

Higher-priority metrics contribute more strongly to trust evaluation.

---

# Step 5 — Simulate Metric Reliability

For each metric:

If metric is mandatory:

* Set success percentage = 100

Else:

* Generate random failure count
* Compute reliability score

Reliability formula:

reliability =
TOTAL_SIMULATION_ATTEMPTS − failures

Assign reliability as metric success percentage.

---

# Step 6 — Calculate Weighted Metric Scores

For each metric:

weighted_score =
priority × success_percentage

Higher:

* priority,
* reliability

produce larger contributions to final trust.

---

# Step 7 — Compute Aggregate Weighted Contribution

Calculate:

grand_total_weighted_value =
sum(all weighted scores)

Calculate:

total_priority_sum =
sum(all priority values)

---

# Step 8 — Apply Fail-Closed Enforcement

Check all mandatory metrics.

If any mandatory metric has:

metric_success_percentage < 1

then:

mandatory_compliance_multiplier = 0

This forces:

Final Trust Score = 0

---

# Step 9 — Compute Final Trust Score

Calculate raw score:

raw_score =
grand_total_weighted_value / total_priority_sum

Apply compliance multiplier:

normalized_score =
raw_score × mandatory_compliance_multiplier

Normalize to 0–10 scale:

final_trust_score =
(normalized_score × TRUST_SCORE_SCALE) / 100

---

# Step 10 — Classify Security Posture

If:

* score > 9 → VERY HIGH
* score > 8 → HIGH
* score > 7 → MODERATE
* otherwise → LOW

---

# Step 11 — Generate Audit Reports

For each vendor:

Generate forensic-style audit report containing:

* metric table,
* weighted scores,
* trust score,
* compliance status,
* security classification.

Save report into vendor-specific text file.

---

# Step 12 — Generate Consolidated Trust Summary

Display:

* all vendor scores,
* classifications,
* failed mandatory controls.

---

# Step 13 — End System Execution

Terminate execution successfully.

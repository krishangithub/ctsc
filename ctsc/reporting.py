from datetime import datetime

from typing import Dict, Tuple, List

from .config import (
    TOTAL_METRICS,
    MANDATORY_METRICS_COUNT,
    TOTAL_SIMULATION_ATTEMPTS,
    MAX_FAILURE_THRESHOLD,
    TRUST_SCORE_SCALE
)

from .engine import (
    calculate_all_vendors_trust_scores
)

# =============================================================================
# AUDIT REPORT GENERATION ENGINE
# =============================================================================

def generate_vendor_audit_report(
    vendor_name: str,
    metrics_registry: Dict[str, dict],
    final_trust_score: float,
    failed_mandatory_metrics: List[str],
) -> None:
    """
    Generates a detailed audit report for a single cloud vendor.
    Prints to console and saves to a vendor-specific file.
    """

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_lines: List[str] = []

    report_lines.append("=" * 95)
    report_lines.append(f"CLOUD VENDOR TRUST SCORE REPORT — {vendor_name}")
    report_lines.append(f"Generated On: {timestamp}")
    report_lines.append("=" * 95)

    # ---------------------------------------------------------
    # Simulation / Model Settings
    # ---------------------------------------------------------
    report_lines.append("\nSIMULATION SETTINGS")
    report_lines.append(f"Total Metrics Used: {TOTAL_METRICS}")
    report_lines.append(f"Mandatory Metrics: {MANDATORY_METRICS_COUNT}")
    report_lines.append(f"Optional Metrics: {TOTAL_METRICS - MANDATORY_METRICS_COUNT}")
    report_lines.append(f"Simulation Attempts: {TOTAL_SIMULATION_ATTEMPTS}")
    report_lines.append(f"Max Failure Threshold: {MAX_FAILURE_THRESHOLD}")
    report_lines.append(f"Trust Score Scale: {TRUST_SCORE_SCALE}")

    # ---------------------------------------------------------
    # Detailed Metric Table
    # ---------------------------------------------------------
    report_lines.append("\nDETAILED METRIC RESULTS")
    report_lines.append("-" * 95)
    report_lines.append(
        "{:<50} {:>12} {:>14} {:>18}".format(
            "Metric Name", "Priority", "Success", "Weighted Score"
        )
    )

    for metric_name, metric_data in metrics_registry.items():
        report_lines.append(
            "{:<50} {:>12} {:>14} {:>18}".format(
                metric_name,
                metric_data["priority_value"],
                metric_data["metric_success_percentage"],
                metric_data["computed_weighted_score"],
            )
        )

    # ---------------------------------------------------------
    # Final Trust Score
    # ---------------------------------------------------------
    report_lines.append("\nFINAL TRUST SCORE")
    report_lines.append("-" * 95)
    report_lines.append(
        f"Final Trust Score (0–{TRUST_SCORE_SCALE}): {round(final_trust_score, 4)}"
    )

    # Mandatory failure notice
    if failed_mandatory_metrics:
        report_lines.append("\nMANDATORY COMPLIANCE FAILURE — SCORE FORCED TO ZERO")
        for metric in failed_mandatory_metrics:
            report_lines.append(f" - {metric}")

    # ---------------------------------------------------------
    # Security Classification Verdict
    # ---------------------------------------------------------
    report_lines.append("\nSECURITY CLASSIFICATION RESULT")

    if final_trust_score > 9:
        verdict = "VERY HIGH — Strong performance under the defined assessment criteria"
    elif final_trust_score > 8:
        verdict = "HIGH — Good performance under the defined assessment criteria"
    elif final_trust_score > 7:
        verdict = "MODERATE — Moderate performance under the defined assessment criteria"
    else:
        verdict = "LOW — Areas requiring further assessment or improvement"

    report_lines.append(verdict)
    report_lines.append("=" * 95)

    # ---------------------------------------------------------
    # Print to Console
    # ---------------------------------------------------------
    print("\n".join(report_lines))

    # ---------------------------------------------------------
    # Save Vendor-Specific File
    # ---------------------------------------------------------
    file_name = f"{vendor_name.lower().replace(' ', '_')}_trust_audit.txt"

    with open(file_name, "w", encoding="utf-8") as file:
        file.write("\n".join(report_lines))

def generate_all_vendor_reports(
    vendors_metrics: Dict[str, Dict[str, dict]],
    trust_results: Dict[str, Tuple[float, List[str]]],
) -> None:
    """
    Generates audit report for each cloud vendor individually.
    """

    for vendor, metrics_registry in vendors_metrics.items():
        final_score, failed_metrics = trust_results[vendor]

        generate_vendor_audit_report(
            vendor,
            metrics_registry,
            final_score,
            failed_metrics,
        )

def print_all_vendor_metrics(vendors_metrics: Dict[str, Dict[str, dict]]) -> None:
    """
    Prints the full metric registry for every cloud vendor
    in a structured audit-friendly format.
    """

    print("\n" + "=" * 80)
    print("CLOUD TRUST ASSESSMENT SCORE ENGINE — METRIC REGISTRY AUDIT VIEW")
    print("=" * 80)

    for vendor, metrics in vendors_metrics.items():
        print(f"\n\nCLOUD VENDOR: {vendor}")
        print("-" * 80)

        for metric_name, data in metrics.items():
            print(f"\nMetric: {metric_name}")
            print(f"  Priority Value        : {data['priority_value']}")
            print(f"  Metric Success Percentage     : {data['metric_success_percentage']}")
            print(f"  Computed Weighted     : {data['computed_weighted_score']}")
            print(f"  Must Be Implemented   : {data['must_be_implemented']}")

        print("\n" + "-" * 80)
        print(f"TOTAL METRICS PRINTED FOR {vendor}: {len(metrics)}")
        print("-" * 80)

    print("\n" + "=" * 80)
    print("END OF CLOUD TRUST ASSESSMENT METRIC AUDIT REPORT")
    print("=" * 80)

def print_consolidated_trust_score_for_all_vendors(vendors_metrics: Dict[str, Dict[str, dict]]) -> None:
    
    print("\n" + "=" * 80)
    print("CLOUD TRUST SCORES (0–10 SCALE) LEGENDS")
    print("=" * 80)
    print("final_trust_score > 9 ::: VERY HIGH — Strong result under the defined assessment model")
    print("final_trust_score > 8 ::: HIGH — Favourable result under the defined assessment model")
    print("final_trust_score > 7 ::: MODERATE — Intermediate result under the defined assessment model")
    print("final_trust_score < 7 ::: LOW — Further assessment may be warranted")
  
    print("\n" + "=" * 80)
    print("FINAL CLOUD TRUST ASSESSMENT SCORES (0–10 SCALE)")
    print("=" * 80)

    trust_results = calculate_all_vendors_trust_scores(vendors_metrics)

    for vendor, (score, failed_metrics) in trust_results.items():
        if score > 9:
            print(
                f"{vendor:15s} → Trust Assessment Score: {score}",
                "(VERY HIGH — Strong result under the defined assessment model)"
            )
        elif score > 8:
            print(
                f"{vendor:15s} → Trust Assessment Score: {score}",
                "(HIGH — Favourable result under the defined assessment model)"
            )
        elif score > 7:
            print(
                f"{vendor:15s} → Trust Assessment Score: {score}",
                "(MODERATE — Intermediate result under the defined assessment model)"
            )
        else:
            print(
                f"{vendor:15s} → Trust Assessment Score: {score}",
                "(LOW — Further assessment may be warranted)"
            )

        if failed_metrics:
            print("   Failed Mandatory Metrics:")
            for m in failed_metrics:
                print(f"      - {m}")


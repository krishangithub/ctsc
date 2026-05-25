"""
Full execution example for Cloud Trust Score Calculator (CTSC)

This script:
1. Initializes all cloud vendor metrics
2. Simulates metric reliability
3. Calculates trust scores
4. Generates audit reports
5. Prints consolidated trust score summary
"""

from ctsc.metrics import initialize_all_vendor_metrics

from ctsc.simulation import (
    simulate_metric_success_for_all_vendors
)

from ctsc.engine import (
    calculate_all_vendors_trust_scores
)

from ctsc.reporting import (
    generate_all_vendor_reports,
    print_consolidated_trust_score_for_all_vendors
)


def main():

    # ---------------------------------------------------------
    # STEP 1 — Initialize vendor metrics
    # ---------------------------------------------------------
    vendors_metrics = initialize_all_vendor_metrics()

    # ---------------------------------------------------------
    # STEP 2 — Simulate metric reliability
    # ---------------------------------------------------------
    simulate_metric_success_for_all_vendors(
        vendors_metrics
    )

    # ---------------------------------------------------------
    # STEP 3 — Calculate trust scores
    # ---------------------------------------------------------
    trust_results = calculate_all_vendors_trust_scores(
        vendors_metrics
    )

    # ---------------------------------------------------------
    # STEP 4 — Generate vendor audit reports
    # ---------------------------------------------------------
    generate_all_vendor_reports(
        vendors_metrics,
        trust_results
    )

    # ---------------------------------------------------------
    # STEP 5 — Print consolidated summary
    # ---------------------------------------------------------
    print_consolidated_trust_score_for_all_vendors(
        vendors_metrics
    )


if __name__ == "__main__":
    main()
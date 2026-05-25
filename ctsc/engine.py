from .config import TRUST_SCORE_SCALE

# =============================================================================
# TRUST SCORE COMPUTATION ENGINE
# =============================================================================

def calculate_vendor_trust_score(
    metrics_registry: Dict[str, dict]
) -> Tuple[float, List[str]]:
    """
    Compute normalized **0–10 Trust Score** for a single vendor.

    FORMULA
    -------
    weighted_score = priority × success

    final_score =
        ( Σ weighted_scores / Σ priority ) × mandatory_compliance_multiplier
        → normalized to 0–10 scale

    RETURNS
    -------
    (final_score, failed_mandatory_metrics)
    """

    mandatory_compliance_multiplier = 1
    grand_total_weighted_value = 0.0
    total_priority_sum = 0.0
    failed_mandatory_metrics: List[str] = []

    # -----------------------------------
    # Compute weighted metric contributions
    # -----------------------------------
    for metric_name, metric_data in metrics_registry.items():

        weighted_score = (
            metric_data["priority_value"]
            * metric_data["metric_success_percentage"]
        )

        metric_data["computed_weighted_score"] = round(weighted_score, 3)

        grand_total_weighted_value += metric_data["computed_weighted_score"]
        total_priority_sum += metric_data["priority_value"]

        # -----------------------------------
        # Fail-Closed Mandatory Enforcement
        # -----------------------------------
        if (
            metric_data["must_be_implemented"]
            and metric_data["metric_success_percentage"] < 1.0
        ):
            mandatory_compliance_multiplier = 0
            failed_mandatory_metrics.append(metric_name)

    # -----------------------------------
    # Final Trust Score Formula
    # -----------------------------------
    if total_priority_sum == 0:
        return 0.0, failed_mandatory_metrics

    raw_score = (grand_total_weighted_value / total_priority_sum)
    normalized_score = raw_score * mandatory_compliance_multiplier

    # Normalize to 0–10 scale
    final_trust_score = round(normalized_score * TRUST_SCORE_SCALE, 4, )/100
    
    return final_trust_score, failed_mandatory_metrics

def calculate_all_vendors_trust_scores(
    vendors_metrics: Dict[str, Dict[str, dict]]
) -> Dict[str, Tuple[float, List[str]]]:
    """
    Computes trust scores for all cloud vendors.
    """

    results: Dict[str, Tuple[float, List[str]]] = {}

    for vendor, metrics_registry in vendors_metrics.items():
        results[vendor] = calculate_vendor_trust_score(metrics_registry)

    return results


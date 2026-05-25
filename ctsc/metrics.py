from .config import (
    TOTAL_METRICS,
    MANDATORY_METRICS_COUNT,
    VENDORS
)

# NOTE: These names MUST remain unchanged for scientific equivalence
METRIC_NAMES = [
    ##Mandatory metrics to be implemented
    "Data Encryption at Rest",
    "Data Encryption in Transit",
    "Data Encryption in Use",
    "Identity & Access Management",
    "Multi-Factor Authentication",
    "Privileged Access Management",
    "Secure Key Management",
    "Hardware Security Module Support",
    "Secure Boot Enforcement",
    "Runtime Workload Protection",
    "Secure API Gateway",
    "Network Firewall Enforcement",
    "Intrusion Detection System",
    "Intrusion Prevention System",
    "Vulnerability Scanning Coverage",
    "Patch Management Compliance",
    "Security Incident Response SLA",
    "Audit Logging & Monitoring",
    "Secure Backup & Recovery",
    "Disaster Recovery Readiness",

    ##Optional but should be implemented metrics 
    "Weak Password Detection",
    "Failed Login Rate",
    "Brute Force Protection",
    "Role Misassignment Detection",
    "Unauthorized Access Attempts",
    "Zero Trust Architecture Adoption",
    "Endpoint Security Coverage",
    "Secure Configuration Compliance",
    "Malware Detection Rate",
    "Phishing Detection Rate",
    "DDoS Mitigation Readiness",
    "Secure SDLC Compliance",
    "Code Vulnerability Density",
    "Secure Container Runtime",
    "Kubernetes Security Controls",
    "Image Vulnerability Scanning",
    "Cloud Misconfiguration Detection",
    "Secure Secrets Management",
    "Tokenization & Masking Controls",
    "Data Loss Prevention",
    "Cloud Asset Inventory Accuracy",
    "Shadow IT Detection",
    "Network Segmentation Score",
    "Secure VPN Usage","GDPR Compliance",
    "HIPAA Compliance",
    "SOC2 Compliance",
    "ISO 27001 Compliance",
    "PCI-DSS Compliance",
    "Secure Remote Access",
    "Security Awareness Training Coverage",
    "Insider Threat Monitoring",
    "Behavioral Anomaly Detection",
    "Security Policy Violation Rate",
    "Mean Time to Detect",
    "Mean Time to Respond",
    "Incident Containment Efficiency",
    "Ransomware Protection Effectiveness",
    "Backup Integrity Score",
    "Restore Success Rate",
    "Secure Software Supply Chain",
    "Third Party Risk Score",
    "Vendor Risk Assessment Coverage",
    "Certificate Expiry Monitoring",
    "TLS Configuration Strength",
    "Cryptographic Algorithm Strength",
    "Secure Email Gateway Protection",
    "Spam Blocking Effectiveness",
    "Web Application Firewall Coverage",
    "Secure Mobile Access Controls",
    "Cloud Workload Hardening Score",
    "Secure DevOps Pipeline Coverage",
    "Infrastructure-as-Code Security",
    "Security Automation Maturity",
    "Threat Intelligence Integration",
    "Attack Surface Reduction Score",
    "Security Telemetry Coverage",
    "Secure Identity Federation",
    "Secure SaaS Configuration",
    "Data Residency Compliance",
    "Secure Multi-Region Redundancy",
    "High Availability Readiness",
    "SLA Uptime Compliance",
    "Latency Reliability Score",
    "Failover Recovery Time",
    "Business Continuity Preparedness",
    "Secure Storage Lifecycle Controls",
    "Immutable Storage Adoption",
    "Secure Data Archival",
    "Secure Log Retention",
    "Secure System Hardening Score",
    "Secure Endpoint Configuration",
    "Endpoint Patch Compliance",
    "Secure DNS Configuration",
    "Secure Load Balancing",
    "Secure API Rate Limiting",
    "Secure CI/CD Pipeline Integrity",
    "Secure Audit Trail Completeness",
    "Cloud Governance Maturity",
    "Overall Security Posture Index",
]

def initialize_all_vendor_metrics() -> Dict[str, Dict[str, dict]]:
    """
    Create deterministic metric registries for every cloud vendor.

    LOGIC
    -----
    • Each vendor receives an **independent 100-metric container**
    • Priority values descend **100 → 1** for deterministic weighting
    • First 20 metrics are flagged **mandatory (fail-closed)**

    RETURNS
    -------
    Dict[vendor → Dict[metric → metric_state]]
    """

    vendors_metrics: Dict[str, Dict[str, dict]] = {}

    for vendor in VENDORS:
        metrics_registry: Dict[str, dict] = {}

        # Assign descending priorities from TOTAL_METRICS → 1
        for index, metric_name in enumerate(METRIC_NAMES):

            priority_value = TOTAL_METRICS - index  # 100, 99, ..., 1
            is_mandatory = index < MANDATORY_METRICS_COUNT

            metrics_registry[metric_name] = {
                "priority_value": priority_value,
                "metric_success_percentage": 0,
                "computed_weighted_score": 0,
                "must_be_implemented": is_mandatory
            }

        vendors_metrics[vendor] = metrics_registry

    return vendors_metrics

# ==========================================
# Phase 23 : Policy Engine
# ==========================================

def evaluate_policy(
    analysis,
    application_context=None,
    communication_context=None
):
    """
    Evaluates organizational DLP policies.

    Returns:
        ALLOW
        WARN
        BLOCK
    """

    sensitive = analysis["Sensitive"]
    risk_score = analysis["Risk Score"]
    reasons = analysis["Reasons"]
    ml_prediction = analysis["ML Prediction"]

    # ----------------------------------
    # Rule 1
    # Critical Secrets
    # ----------------------------------
    if reasons:

        return {
            "policy_action": "BLOCK",
            "policy_reason": "Sensitive credentials detected."
        }

    # ----------------------------------
    # Rule 2
    # High Risk
    # ----------------------------------
    if sensitive and risk_score >= 80:

        return {
            "policy_action": "BLOCK",
            "policy_reason": "High risk sensitive content."
        }

    # ----------------------------------
    # Rule 3
    # Source Code
    # ----------------------------------
    if ml_prediction == "Source Code":

        return {
            "policy_action": "WARN",
            "policy_reason": "Source code detected. Verify before sharing."
        }

    # ----------------------------------
    # Rule 4
    # Safe
    # ----------------------------------
    return {

        "policy_action": "ALLOW",

        "policy_reason": "No policy violation."

    }


print("✅ Policy Engine Ready!")


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    sample = {

        "Sensitive": True,

        "Risk Score": 60,

        "Reasons": [],

        "ML Prediction": "Source Code"

    }

    result = evaluate_policy(sample)

    print("\n========== POLICY RESULT ==========\n")

    for key, value in result.items():

        print(f"{key} : {value}")
"""
====================================================
Decision Engine
====================================================
Context-Aware Evidence Fusion Decision Engine
"""

# ==========================================
# Decision Engine
# ==========================================

def make_decision(
    analysis,
    application_context=None,
    communication_context=None
):
    """
    Combines ML, Rule Engine and Context
    to make the final DLP decision.
    """

    decision_score = 0

    # ----------------------------------
    # ML Evidence
    # Only count confidence if ML predicts CODE
    # ----------------------------------

    if analysis["ml_prediction"] == 1:
        decision_score += analysis["ml_confidence"]

    # ----------------------------------
    # Rule Engine Evidence
    # ----------------------------------

    decision_score += len(analysis["rule_matches"]) * 30

    # ----------------------------------
    # Communication Evidence
    # ----------------------------------

    if communication_context:
        decision_score += 20

    # Prevent score exceeding 100
    decision_score = min(decision_score, 100)

    # ----------------------------------
    # Final Decision
    # ----------------------------------

    if decision_score >= 90:

        decision = "BLOCK"
        risk = "Critical"
        reason = "Sensitive content detected with very high confidence."

    elif decision_score >= 60:

        decision = "WARN"
        risk = "High"
        reason = "Potential sensitive information detected."

    else:

        decision = "ALLOW"
        risk = "Low"
        reason = "No significant risk detected."

    return {

        "decision": decision,

        "risk_level": risk,

        "decision_score": round(decision_score, 2),

        "reason": reason

    }


print("✅ Decision Engine Ready!")


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    analysis = {

        "ml_prediction": 1,

        "ml_confidence": 94,

        "rule_matches": ["Password"],

        "risk_score": 90,

        "prediction_label": "Source Code"

    }

    result = make_decision(

        analysis,

        communication_context=[

            {

                "protocol": "HTTPS"

            }

        ]

    )

    print("\n========== DECISION ==========\n")

    for key, value in result.items():

        print(f"{key} : {value}")
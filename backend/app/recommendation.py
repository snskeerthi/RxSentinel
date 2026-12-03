ACTIONS = {
    "interaction": "Review this combination.",
    "duplicate": "Verify whether the duplicate therapy is intentional.",
    "possible_duplicate": "Check whether both medications of this class are intended.",
    "renal": "Review against the patient's renal function.",
    "pregnancy": "Review suitability in pregnancy.",
    "unmatched": "Confirm the medication name manually.",
}


def recommend(alert):
    return {**alert, "recommendation": ACTIONS[alert["category"]]}

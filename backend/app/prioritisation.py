ORDER = ["CRITICAL", "HIGH", "MODERATE", "LOW", "INFORMATIONAL"]


def prioritise(alerts):
    """Remove exact repeats and put the most serious first. Unknown severities go first for review."""
    unique = {(a["category"], tuple(a["drugs"])): a for a in alerts}
    return sorted(unique.values(),
                  key=lambda a: ORDER.index(a["severity"]) if a["severity"] in ORDER else -1)

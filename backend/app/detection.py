"""Deterministic, reference-driven safety checks."""
from itertools import combinations


def alert(category, drugs, severity, explanation, verify):
    return {"category": category, "drugs": sorted(drugs), "severity": severity,
            "explanation": explanation, "needs_verification": verify}


def detect(patient, matches, medications, interactions):
    alerts = []
    found = [m for m in matches if m["generic"]]
    unsure = {m["generic"] for m in found if m["verify"]}
    generics = [m["generic"] for m in found]
    unique = sorted(set(generics))

    for m in matches:
        if not m["generic"]:
            alerts.append(alert("unmatched", [m["original"]], "LOW",
                                "Name not matched, so it was not safety checked", True))

    for g in unique:
        row = medications[g]
        verify = g in unsure
        if generics.count(g) > 1:
            alerts.append(alert("duplicate", [g], "MODERATE", "Same generic listed more than once", verify))
        if row["renal_flag"] == "1":
            egfr = patient.get("egfr")
            note = f"eGFR {egfr}" if egfr is not None else "eGFR missing, cannot assess"
            alerts.append(alert("renal", [g], "MODERATE", f"Renal adjustment flag; {note}", verify))
        if patient.get("pregnant") and row["pregnancy_category"] in ("D", "X"):
            alerts.append(alert("pregnancy", [g], "HIGH",
                                f"Pregnancy category {row['pregnancy_category']}", verify))

    for a, b in combinations(unique, 2):
        hit = interactions.get(frozenset((a, b)))
        if hit:
            alerts.append(alert("interaction", [a, b], hit["severity"].upper(),
                                hit["description"], bool({a, b} & unsure)))
        if medications[a]["drug_class"] == medications[b]["drug_class"]:
            alerts.append(alert("possible_duplicate", [a, b], "LOW",
                                "Same medication class", bool({a, b} & unsure)))
    return alerts

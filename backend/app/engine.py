from .detection import detect
from .ingestion import load_interactions, load_medications
from .normalisation import build_index, normalise
from .prioritisation import prioritise
from .recommendation import recommend


def assess(patient):
    medications = load_medications()
    index = build_index(medications)
    matches = [normalise(m, index) for m in patient["medications"]]
    alerts = detect(patient, matches, medications, load_interactions())
    return {"patient_id": patient["patient_id"], "medications": matches,
            "alerts": [recommend(a) for a in prioritise(alerts)]}

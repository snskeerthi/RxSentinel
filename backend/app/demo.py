import json

from .engine import assess
from .ingestion import load_patients

for patient in load_patients().values():
    print(json.dumps(assess(patient), indent=2))

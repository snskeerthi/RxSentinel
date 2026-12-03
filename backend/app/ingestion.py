"""Load reference tables and patients. Column names are assumptions."""
import csv
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "sample"


def load_medications():
    with open(DATA / "medications.csv", newline="") as fh:
        return {r["generic_name"]: r for r in csv.DictReader(fh)}


def load_interactions():
    with open(DATA / "interactions.csv", newline="") as fh:
        return {frozenset((r["drug_1"], r["drug_2"])): r for r in csv.DictReader(fh)}


def load_patients():
    return {p["patient_id"]: p for p in json.loads((DATA / "patients.json").read_text())}

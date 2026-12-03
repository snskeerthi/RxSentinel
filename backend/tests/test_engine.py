from app.engine import assess
from app.ingestion import load_patients


def test_demo_patient():
    result = assess(load_patients()["DEMO-1"])
    categories = [a["category"] for a in result["alerts"]]
    assert categories[0] == "interaction"
    assert {"duplicate", "renal"} <= set(categories)
    assert result["medications"][2]["verify"]  # misspelt brand

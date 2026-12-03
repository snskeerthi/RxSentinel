# RxSentinel - The Medication Safety Second Pair of Eyes
Hackathon HC-04. Clinical decision support that reviews a patient's medication list in context.

**Stage: initial skeleton.** The sample data is fictional (DrugA, DrugB) and has no clinical meaning.

## Architecture
Medication list -> Normalise -> Detect (interaction, duplicate, renal, pregnancy)
-> Prioritise -> Recommend -> API -> Dashboard. Evaluation runs separately on the predictions.

## Structure
    backend/app/   ingestion, normalisation, detection, prioritisation, recommendation, API
    backend/evaluation/   metrics (the only code that may read hidden labels)
    backend/tests/
    frontend/      React + TypeScript dashboard
    data/sample/   fictional demo data

## Run
    cd backend
    python -m app.demo                 # core engine, standard library only
    pip install -r requirements.txt
    python -m pytest
    uvicorn app.main:app --reload      # API on http://localhost:8000

    cd frontend
    npm install && npm run dev

## Status
| Feature | State |
|---|---|
| Name matching (exact, brand, fuzzy) | Basic |
| Interaction, duplicate, renal, pregnancy checks | Basic |
| Alert ordering and de-duplication | Basic |
| Recall and near-miss recall functions | Basic |
| Dashboard | Single page placeholder |
| Real datasets, database, interaction map, review actions | Planned |

## Limitations
- CSV column names are assumed; adapt `ingestion.py` to the supplied datasets.
- Severity for duplicate, renal and pregnancy alerts is provisional until checked against the references.

## Disclaimer
RxSentinel is a clinical decision-support tool. Its findings are intended to assist healthcare professionals and do not replace independent clinical judgement. All medication changes and prescribing decisions must be made by a qualified clinician.

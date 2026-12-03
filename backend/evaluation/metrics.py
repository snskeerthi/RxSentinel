"""Compare predictions with labels AFTER prediction. The engine never imports this.
Each issue is a tuple: (patient_id, category, (drug, ...))."""


def score(predicted, truth, near_miss=frozenset()):
    tp = len(predicted & truth)
    precision = tp / len(predicted) if predicted else 0.0
    recall = tp / len(truth) if truth else 0.0
    f1 = 2 * precision * recall / (precision + recall) if tp else 0.0
    nm = len(predicted & near_miss) / len(near_miss) if near_miss else None
    return {"precision": precision, "recall": recall, "f1": f1, "near_miss_recall": nm}

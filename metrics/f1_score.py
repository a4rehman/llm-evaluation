import collections

def calculate_f1_score(prediction: str, reference: str) -> float:
    """
    Calculates the token-level F1 score.
    F1 balances Precision (how much of the output was correct) 
    and Recall (how much of the reference was captured).
    """
    pred_tokens = prediction.lower().split()
    ref_tokens = reference.lower().split()

    if not pred_tokens and not ref_tokens:
        return 1.0 # Both empty means perfect match

    if not pred_tokens or not ref_tokens:
        return 0.0 # One is empty, other is not

    # Count occurrences of each token
    pred_counts = collections.Counter(pred_tokens)
    ref_counts = collections.Counter(ref_tokens)

    # Calculate overlaps (intersection taking duplicates into account)
    overlap = sum((pred_counts & ref_counts).values())

    if overlap == 0:
        return 0.0

    # Precision: Overlap / Total tokens generated
    precision = overlap / len(pred_tokens)
    
    # Recall: Overlap / Total tokens in reference
    recall = overlap / len(ref_tokens)
    
    # F1 Score formula: Harmonic mean
    f1 = 2 * (precision * recall) / (precision + recall)
    return round(f1, 4)

def evaluate_f1_score(predictions: list, references: list) -> float:
    """Batch evaluate F1 score."""
    if len(predictions) != len(references):
        raise ValueError("Lists must be same length.")
    
    return sum(calculate_f1_score(p, r) for p, r in zip(predictions, references)) / len(predictions)

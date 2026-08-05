def token_match(prediction: str, reference: str) -> float:
    """
    Calculates the token-level overlap (Jaccard similarity) between prediction and reference.
    
    Returns:
        A float between 0.0 and 1.0.
    """
    # Your code here
    pred_tokens = set(prediction.lower().split())
    ref_tokens = set(reference.lower().split())
    if not pred_tokens and not ref_tokens:
        return 1.0  # Both empty is a perfect match
    return len(pred_tokens.intersection(ref_tokens)) / len(pred_tokens.union(ref_tokens))

def evaluate_token_match(predictions, references) -> float:
    """
    Evaluates the token-level match for a list of predictions and references.
    
    Args:
        predictions: A list of predicted strings.
        references: A list of reference strings.
    
    Returns:
        The average token-level match score (0.0 to 1.0).
    """
    if len(predictions) != len(references):
        raise ValueError("Predictions and references must have the same length.")
    
    total_score = 0
    for prediction, reference in zip(predictions, references):
        total_score += token_match(prediction, reference)
    
    return total_score / len(predictions)

def exact_match(prediction: str, reference: str) -> int:
    """
    Calculates the exact match score between a prediction and a reference.
    
    Returns:
        1 if they match exactly, 0 otherwise.
    """
    # Your code here
    return 1 if prediction.lower().strip() == reference.lower().strip() else 0

def evaluate_exact_match(predictions, references) -> float:
    """
    Evaluates the exact match score for a list of predictions and references.
    
    Args:
        predictions: A list of predicted strings.
        references: A list of reference strings.
    
    Returns:
        The average exact match score (0.0 to 1.0).
    """
    if len(predictions) != len(references):
        raise ValueError("Predictions and references must have the same length.")
    
    total_score = 0
    for prediction, reference in zip(predictions, references):
        total_score += exact_match(prediction, reference)
    
    return total_score / len(predictions)

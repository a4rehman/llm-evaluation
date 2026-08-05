import math
import collections

def ngrams(tokens, n):
    """Helper to generate n-grams from a list of tokens."""
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]

def calculate_bleu(prediction: str, reference: str, max_n: int = 4) -> float:
    """
    Calculates a basic BLEU score (up to max_n grams).
    BLEU checks how many word sequences (n-grams) in the prediction exist in the reference.
    """
    pred_tokens = prediction.lower().split()
    ref_tokens = reference.lower().split()

    if not pred_tokens and not ref_tokens:
        return 1.0
    if not pred_tokens or not ref_tokens:
        return 0.0

    # Calculate Modified Precision for 1-gram to max_n-gram
    p_n = []
    for n in range(1, max_n + 1):
        pred_ngrams = ngrams(pred_tokens, n)
        ref_ngrams = ngrams(ref_tokens, n)
        
        if not pred_ngrams:
            p_n.append(0.0)
            continue
            
        pred_counts = collections.Counter(pred_ngrams)
        ref_counts = collections.Counter(ref_ngrams)
        
        # Modified precision: clip count to max occurrences in reference
        overlap = 0
        for ngram, count in pred_counts.items():
            overlap += min(count, ref_counts[ngram])
            
        p_n.append(overlap / len(pred_ngrams))

    # If any precision is 0, basic BLEU goes to 0 (since it uses geometric mean)
    if any(p == 0 for p in p_n):
        return 0.0

    # Geometric Mean of precisions
    weights = [1.0 / max_n] * max_n
    s = sum(w * math.log(p) for w, p in zip(weights, p_n))
    
    # Brevity Penalty (punish if prediction is too short)
    if len(pred_tokens) > len(ref_tokens):
        bp = 1.0
    else:
        bp = math.exp(1 - float(len(ref_tokens)) / len(pred_tokens))

    bleu_score = bp * math.exp(s)
    return round(bleu_score, 4)

def evaluate_bleu(predictions: list, references: list) -> float:
    """Batch evaluate BLEU score."""
    if len(predictions) != len(references):
        raise ValueError("Lists must be same length.")
    return sum(calculate_bleu(p, r) for p, r in zip(predictions, references)) / len(predictions)

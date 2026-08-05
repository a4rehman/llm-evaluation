def longest_common_subsequence(pred_tokens, ref_tokens):
    """Calculates the length of the longest common subsequence."""
    m, n = len(pred_tokens), len(ref_tokens)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if pred_tokens[i - 1] == ref_tokens[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]

def calculate_rouge_l(prediction: str, reference: str) -> float:
    """
    Calculates ROUGE-L (Longest Common Subsequence).
    It cares about word order but allows gaps between matching words.
    """
    pred_tokens = prediction.lower().split()
    ref_tokens = reference.lower().split()

    if not pred_tokens and not ref_tokens:
        return 1.0
    if not pred_tokens or not ref_tokens:
        return 0.0

    lcs_length = longest_common_subsequence(pred_tokens, ref_tokens)
    
    if lcs_length == 0:
        return 0.0

    # Recall based on LCS
    recall = lcs_length / len(ref_tokens)
    # Precision based on LCS
    precision = lcs_length / len(pred_tokens)
    
    # F1 Score
    f1 = 2 * (precision * recall) / (precision + recall)
    return round(f1, 4)

def evaluate_rouge_l(predictions: list, references: list) -> float:
    """Batch evaluate ROUGE-L score."""
    if len(predictions) != len(references):
        raise ValueError("Lists must be same length.")
    return sum(calculate_rouge_l(p, r) for p, r in zip(predictions, references)) / len(predictions)
 
def calculate_edit_distance(prediction: str, reference: str) -> int:
    """
    Calculates Levenshtein Edit Distance at the character level.
    How many insertions, deletions, or substitutions are needed to 
    turn the prediction into the reference?
    """
    m, n = len(prediction), len(reference)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0:
                dp[i][j] = j
            elif j == 0:
                dp[i][j] = i
            elif prediction[i - 1].lower() == reference[j - 1].lower():
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i][j - 1],      # Insert
                                   dp[i - 1][j],      # Remove
                                   dp[i - 1][j - 1])  # Replace
    return dp[m][n]

def evaluate_edit_distance(predictions: list, references: list) -> float:
    """Batch evaluate Edit Distance (returns average distance, lower is better)."""
    if len(predictions) != len(references):
        raise ValueError("Lists must be same length.")
    return sum(calculate_edit_distance(p, r) for p, r in zip(predictions, references)) / len(predictions)

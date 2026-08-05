import sys
import os

# Fix Windows console encoding for emojis / unicode
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Ensure the metrics folder can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from metrics.exact_match import exact_match
from metrics.token_match import token_match
from metrics.f1_score import calculate_f1_score
from metrics.bleu import calculate_bleu
from metrics.rouge import calculate_rouge_l
from metrics.edit_distance import calculate_edit_distance

def run_evaluation(prediction: str, reference: str):
    print("="*50)
    print(f"🎯 Reference : '{reference}'")
    print(f"🤖 Prediction: '{prediction}'")
    print("-" * 50)
    
    # 1. Exact Match
    em = exact_match(prediction, reference)
    print(f"1. Exact Match   : {em} (1=Perfect, 0=Fail)")
    
    # 2. Token Match (Jaccard)
    tm = token_match(prediction, reference)
    print(f"2. Token Match   : {tm:.4f}")
    
    # 3. F1 Score
    f1 = calculate_f1_score(prediction, reference)
    print(f"3. F1 Score      : {f1:.4f}")
    
    # 4. BLEU Score
    bleu = calculate_bleu(prediction, reference)
    print(f"4. BLEU Score    : {bleu:.4f}")
    
    # 5. ROUGE-L Score
    rouge = calculate_rouge_l(prediction, reference)
    print(f"5. ROUGE-L Score : {rouge:.4f}")
    
    # 6. Edit Distance
    ed = calculate_edit_distance(prediction, reference)
    print(f"6. Edit Distance : {ed} (Lower is better)")
    print("="*50 + "\n")

if __name__ == "__main__":
    print("\n🚀 Starting Evaluation Tests...\n")

    # Scenario 1: Exact Match (Perfect)
    run_evaluation(
        prediction="Jane is the CEO.",
        reference="Jane is the CEO."
    )

    # Scenario 2: Different Word Order (Fails Exact, Passes Token)
    run_evaluation(
        prediction="The CEO is Jane.",
        reference="Jane is the CEO."
    )

    # Scenario 3: Hallucination / Yapping (Hurts Precision/F1)
    run_evaluation(
        prediction="Jane is the CEO and she is very cool and likes pizza.",
        reference="Jane is the CEO."
    )

    # Scenario 4: Missing Information (Hurts Recall/F1)
    run_evaluation(
        prediction="Jane",
        reference="Jane is the CEO of the company."
    )

    # Scenario 5: Synonym / Semantic Meaning (Traditional metrics fail here!)
    run_evaluation(
        prediction="Jane is the Chief Executive Officer.",
        reference="Jane is the CEO."
    )

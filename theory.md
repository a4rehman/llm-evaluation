# LLM Evaluation Theory

Evaluating Large Language Models (LLMs) is fundamentally different from traditional software testing. In traditional software, `2 + 2 = 4` every single time. With LLMs, if you ask "Why is the sky blue?", you can get a hundred different answers, and all of them might be correct. 

Because of this "Generative AI Problem", we need specific metrics to measure how "good" a model's response is compared to a reference answer.

---

## 1. Exact Match (EM)

**What is it?**  
The most primitive metric. It checks if the prediction is **100% identical** to the reference.

**How it works:**  
`prediction.lower().strip() == reference.lower().strip()`

**Pros:**  
- Very fast.
- Completely objective.

**Cons:**  
- Extremely brittle. "It is raining" and "It's raining" mean the same thing, but Exact Match gives a score of 0.

**When to use it:**  
- Multiple-choice questions (e.g., Outputting "A", "B", "C").
- Strict JSON output extraction.

---

## 2. Token Match (Jaccard Similarity)

**What is it?**  
Instead of matching the whole sentence, it breaks the sentence into words (tokens) and checks the overlap.

**How it works:**  
`Score = (Number of overlapping words) / (Total unique words in both sentences)`  
This is also known as Intersection over Union (IoU).

**Pros:**  
- Solves the word-order problem. "Jane is CEO" and "CEO is Jane" get a perfect score.

**Cons:**  
- Doesn't understand synonyms. "CEO" vs "Chief Executive" will penalize the score.
- Ignores grammar completely.

---

## 3. F1 Score (Token-level)

**What is it?**  
F1 Score is the industry standard for traditional NLP tasks (like Question Answering). It breaks Token Match into two deeper concepts: **Precision** and **Recall**.

- **Precision:** Out of all the words the LLM generated, how many were correct? (Penalizes Hallucination/Yapping)
- **Recall:** Out of all the words in the reference, how many did the LLM capture? (Penalizes missing information)

**How it works:**  
`F1 = 2 * (Precision * Recall) / (Precision + Recall)`

**When to use it:**  
- Fact extraction.
- Short-form Question Answering.

---

## 4. BLEU (Bilingual Evaluation Understudy)

**What is it?**  
Invented in 2002 for Machine Translation. It checks how many sequences of words (n-grams) from the prediction match the reference.

**How it works:**  
It calculates the precision of 1-grams (single words), 2-grams (pairs), 3-grams, and 4-grams, and averages them. It also applies a **Brevity Penalty** so the model can't cheat by giving a very short, safe answer.

**When to use it:**  
- Machine Translation tasks. (Rarely used for modern chatbots because it focuses too heavily on exact phrasing rather than meaning).

---

## 5. ROUGE-L (Recall-Oriented Understudy for Gisting Evaluation)

**What is it?**  
While BLEU is Precision-focused, ROUGE is Recall-focused. The "L" in ROUGE-L stands for **Longest Common Subsequence (LCS)**. 

**How it works:**  
It finds the longest sequence of words that appear in both texts in the same order (but they don't have to be right next to each other). 

**When to use it:**  
- Text Summarization.
- Ensuring a RAG system didn't miss key context from the retrieved documents.

---

## 6. Edit Distance (Levenshtein Distance)

**What is it?**  
Measures how many single-character edits (insertions, deletions, or substitutions) are required to change the predicted string into the reference string.

**How it works:**  
- Reference: "Kitten"
- Prediction: "Sitting"
- Distance: 3 (Substitute K with S, e with i, insert g).

**When to use it:**  
- Evaluating Code Generation (fixing syntax errors).
- Spelling correction models.

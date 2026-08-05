Phase 1, Task 1: Exact Match (EM)
📖 Theory
What is Exact Match? Exact Match is the most primitive, traditional evaluation metric. As the name suggests, it checks whether the LLM's predicted string is exactly identical to the reference (ground truth) string.

If the prediction perfectly matches the reference, the score is 1. Otherwise, the score is 0.

Why does it exist? Before Generative AI (like GPT-4), we had predictive NLP tasks like text classification (e.g., "Positive" vs "Negative") or extractive Question Answering (extracting a specific span of text). For those, if the model predicted "Positive" and the answer was "Positive", it was a 100% success.

Pros:

Extremely fast to compute: No embeddings or LLM calls needed.
Objective and deterministic: There's no ambiguity. A match is a match.
Cons (The Generative AI Problem): Exact Match is notoriously brittle for LLMs.

Reference: "The sky is blue."
Prediction: "the sky is blue" (Fails due to lowercase)
Prediction: "The sky is blue" (Fails due to missing period)
Prediction: "It's a blue sky." (Fails entirely, despite being factually correct)
Industry Best Practice (When to use it today): In modern LLMOps, we almost never use Exact Match for free-text generation (like chatbots). However, it is highly valuable when evaluating:

Classification Tasks: "Is this query toxic? Output Yes/No."
Structured Extraction: Outputting a specific JSON schema, a category ID, or a strict entity name.
Multiple Choice Question (MCQ) Benchmarks: Like the MMLU benchmark, where the model just needs to output "A", "B", "C", or "D".
🛠️ Your Task
I want you to create the first file of our framework.

Phase 1, Task 2: BLEU (Bilingual Evaluation Understudy)
📖 Theory
What is BLEU? Invented in 2002, BLEU (Bilingual Evaluation Understudy) was designed specifically for Machine Translation (e.g., English to French). It was a revolutionary step forward because, for the first time, we could evaluate translation quality without humans reading every single sentence.

The Core Concept: Modified N-Gram Precision
Instead of checking for exact matches (like Task 1), BLEU checks how many sequences of words (n-grams) in the prediction appear in the reference.

Modified Precision: Standard n-gram precision counts every occurrence. If the reference is "cat cat" and the prediction is "cat cat cat", standard precision would be 100% (3/3). This is unfair. So BLEU uses "Modified Precision": It caps the count of a predicted word by how many times it appears in the reference. (In our example, it would be 2/3).
Brevity Penalty: Long, rambling answers can cheat BLEU by cramming in lots of matching words. So if the prediction is much shorter than the reference, the score is penalized.
How to Calculate It (Conceptual)
Calculate the "Modified Precision" for:

Unigrams (1-word chunks): "The", "cat", "sat"
Bigrams (2-word chunks): "The cat", "cat sat"
Trigrams (3-word chunks): "The cat sat"
Calculate the "Brevity Penalty" (BP) if the output is too short.
Combine these using the geometric mean.
Formula: BLEU = BP × exp( Σ(w_n * log(p_n)) )
Where p_n is the modified precision for n-grams (usually up to 4), and w_n is the weight (usually equal, like 0.25 each).
Pros:

Fast and simple to code.
Widely understood baseline in Machine Translation.
Cons (The Generative AI Problem):

Poor correlation with human judgment for modern LLMs.
Focuses on "repetition" rather than "meaning".
Reference: "The cat sat on the mat."
Prediction: "The cat sat on the cat." (BLEU penalizes the repeated "cat", even though the meaning is close).
Prediction: "A feline rested upon the rug." (BLEU scores this close to 0 because none of the words match, even though it means the same thing).
Industry Best Practice (When to use it today): BLEU is almost a "historical artifact" for evaluating chatbots or instruction-following models. However, it is still occasionally used in:

Academic research (as a baseline to compare against).
Specific Machine Translation pipelines.
🛠️ Your Task
Create a new file in the same directory called `metrics/bleu.py`. You do not need to import any special libraries; you can implement the math using standard Python math operations.

Phase 1, Task 3: ROUGE-L (Recall-Oriented Understudy for Gisting Evaluation - Longest Common Subsequence)
📖 Theory
What is ROUGE? ROUGE is a set of metrics developed by Chin-Yew Lin in 2004, specifically designed for evaluating automatic text summarization. While BLEU focuses on how well the output matches the reference (precision-heavy), ROUGE focuses on how much of the reference is captured in the output (recall-heavy).

Why do we need it? Summarization is different from translation. In translation, the structure is rigid. In summarization, if the summary captures all the key points but uses different phrasing, it is still a good summary.

The Core Concept: Longest Common Subsequence (LCS)
ROUGE-L doesn't care about word order in the way BLEU does, but it cares about the sequence.

Longest Common Subsequence (LCS): It finds the longest sequence of words that appear in both the reference and the prediction, in the same order, but not necessarily contiguously.
Example:
Reference: "The quick brown fox jumps over the lazy dog"
Prediction: "The brown fox jumps the lazy dog" (Matches: "The brown fox jumps the lazy dog")
ROUGE-L uses the LCS to calculate Recall, Precision, and an F1-Score.
How to Calculate It (Conceptual)
Recall: How much of the reference did we capture? (LCS length / Reference length)
Precision: How much of what we said was relevant? (LCS length / Prediction length)
F1-Score: The harmonic mean of Recall and Precision.
Formula: ROUGE-L = F1 = (1 + β²) * R * P / (β² * R + P)
(Where β=1 for the standard F1 score).
Pros:

Better correlation with human judgment for summaries than BLEU.
Rewards fluency and capturing key information.
Cons:

Still not perfect for abstractive summarization (where the model invents new sentences).
Calculation is slightly more complex than BLEU (requires dynamic programming for LCS).
Industry Best Practice (When to use it today): ROUGE-L is the gold standard for:

Text Summarization tasks.
Evaluating the quality of generated answers in RAG systems (Retrieval Augmented Generation) to ensure the model didn't hallucinate facts not present in the retrieved context.
🛠️ Your Task
Create a new file called `metrics/rouge_l.py`.  
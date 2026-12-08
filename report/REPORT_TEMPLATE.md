# Product Review Intelligence — Technical Report

> Complete only after running the notebooks on the documented dataset. Replace every bracketed field with measured results. Do not invent metrics or examples.

## 1. Abstract
[Problem, methods, dataset, best measured result.]

## 2. Introduction and problem statement
[Task, input/output, topic coverage.]
### Hypotheses
- H1: TF-IDF bigrams improve sentiment macro-F1 over unigrams.
- H2: Extractive summaries achieve measurable lexical overlap with reviewer-written Summary fields.

## 3. Dataset and split
[Dataset version, source, licence, size, fields, class balance, 70/15/15 split, seed.]

## 4. Preprocessing
[Cleaning decisions, tokenization, stop-word/negation handling, stemming, duplicate removal.]

## 5. Methodology
[BoW, TF-IDF, Word2Vec, averaged document embeddings, classifiers, cosine similarity, extractive summarizers.]

## 6. Baseline
[Majority-class sentiment baseline and Lead-2 summary baseline.]

## 7. Experimental setup and hyperparameters
[All tested settings, seeds, fair comparison protocol.]

## 8. Results
[Insert actual classification and ROUGE tables/figures.]

## 9. Method comparison and hypothesis verdicts
[Use measured validation/test results. Test only once after choices are fixed.]

## 10. Ablation study
[Word2Vec preprocessing/representation ablation and product-digest cosine redundancy filtering ablation.]

## 11. Error analysis
[At least 10 actual classification errors and 10 summary failures, grouped by type and interpreted manually.]

## 12. Discussion and limitations
[Class imbalance, rating-derived sentiment labels, review-summary subjectivity, extractive coherence, product overlap across splits.]

## 13. Ethical considerations
[Bias, privacy, misuse, limitations of rating-as-sentiment.]

## 14. Conclusion and future work
[Evidence-based conclusions.]

## 15. References
[Dataset, course labs, libraries, papers and other external sources.]

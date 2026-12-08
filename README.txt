PRODUCT REVIEW INTELLIGENCE — NLP AI407
Pharos University in Alexandria | Fall 2026

TEAM: <ADD TEAM NAME AND MEMBERS>

1. PROBLEM AND TOPICS
Input: Amazon Fine Food review text and product ID.
Output: positive/negative sentiment, an extractive short review summary, and a
product digest with representative positive and negative review sentences.
Topics: Text Representation, Word Embedding, Text Classification, Similarity
Measures, Summarization. Transformers and attention are not used.

2. DATASET
Amazon Fine Food Reviews (Kaggle), originally described in:
J. McAuley and J. Leskovec, "From amateurs to connoisseurs: modeling the
 ამ
evolution of user expertise through online reviews", WWW 2013.
Download Reviews.csv from the Kaggle dataset page linked in links.txt and place
it at data/raw/Reviews.csv. Do not include raw data in the submission ZIP.
Confirm and record the dataset version, licence, file size and source URL in
results/statistics/dataset_info.json / the report.

3. ENVIRONMENT
Recommended: Google Colab, Python 3.10 or newer.
Install: pip install -r requirements.txt
The notebooks also contain Colab Drive mounting cells. Put this folder in
MyDrive/Product_Review_Intelligence, or change PROJECT_DIR for another path.

4. RUN ORDER
Run each notebook from top to bottom:
  01_data_and_preprocessing.ipynb
  02_representations_and_embeddings.ipynb
  03_summarization_and_similarity.ipynb
  04_error_analysis.ipynb
  05_demo.ipynb
Notebook 02 is the existing Person 2 notebook; it trains Word2Vec on train only,
compares sparse and dense representations, tunes Naive Bayes / Logistic
Regression / Linear SVM on validation, and evaluates the fixed choices on test.
Notebook 03 implements Lead-2, Luhn, TF-IDF sentence scoring, scratch ROUGE-1
and ROUGE-L, product-level cosine-similarity digest and an ablation.
Notebook 04 exports concrete classification and summary error cases.
Notebook 05 launches the Gradio live demo. In Colab, allow the Gradio share
link when prompted.

5. OUTPUTS
data/processed/: cleaned data, leakage-free train/validation/test CSVs,
BoW/TF-IDF matrices, vectorizers and averaged Word2Vec document vectors.
results/statistics/: split sizes, dataset metadata, model comparisons,
ROUGE results, predictions, digests, ablations and error analysis.
results/figures/: EDA, model and summary comparison figures.
results/models/: trained Word2Vec model and classifiers.

6. DATA SPLIT AND EVALUATION
Person 1 creates a stratified 70/15/15 split (seed 42) after excluding neutral
3-star reviews and removing duplicate cleaned review text. The test set is
reserved for final evaluation. Person 2 selects settings using validation and
reports three Word2Vec seeds (42, 43, 44). Person 3 uses original review
sentences; ROUGE is evaluated only where the reviewer-written Summary is
non-empty. The `Summary` field is a short user-written reference and may be
abstractive, so ROUGE is a lexical-overlap measure rather than a complete
quality judgment.

7. LIMITATIONS / ITEMS TO COMPLETE
- Add team name, member names, contribution logs, report and presentation.
- Add dataset licence/version/size and exact dataset citation after downloading.
- The raw Kaggle dataset is not bundled. Therefore the notebooks cannot produce
  authentic project metrics until Reviews.csv is added and notebooks 01–04 run.
- Run all notebooks in a clean Colab runtime before submission. Do not report
  synthetic checks as project results.
- Review at least 10 actual classification mistakes and 10 summary failures
  manually; refine the heuristic error categories and explain causes in report.
- The ZIP must include the final 10–15 page report and slides before submission.

8. CREDITS
Dataset: J. McAuley and J. Leskovec, WWW 2013 (Amazon Fine Food Reviews).
Course labs: text representation / BoW / TF-IDF, and text summarization / Luhn.
Libraries: pandas, NumPy, SciPy, scikit-learn, NLTK, gensim, matplotlib, joblib,
and Gradio. Cite exact versions and any adapted code in the final report.

# Run instructions

## Google Colab (recommended)
1. Upload the project folder to Google Drive at `MyDrive/Product_Review_Intelligence`.
2. Upload the Kaggle `Reviews.csv` file to `data/raw/Reviews.csv`.
3. Open each notebook in the order below and choose Runtime → Run all. Approve Drive mounting.
4. Run `05_demo.ipynb` last and open the Gradio public link shown by Colab.

Order:
1. `notebooks/01_data_and_preprocessing.ipynb`
2. `notebooks/02_representations_and_embeddings.ipynb`
3. `notebooks/03_summarization_and_similarity.ipynb`
4. `notebooks/04_error_analysis.ipynb`
5. `notebooks/05_demo.ipynb`

## Local Jupyter
Use Python 3.10+ in a fresh virtual environment:
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m nltk.downloader stopwords
cd notebooks
jupyter notebook
```
Keep the working directory inside `notebooks` when running the notebooks, because their laptop path is relative to that folder. Run the five notebooks in the same order listed above. For automated execution from the `notebooks` directory:
```bash
jupyter nbconvert --to notebook --execute 01_data_and_preprocessing.ipynb --output 01_executed.ipynb
jupyter nbconvert --to notebook --execute 02_representations_and_embeddings.ipynb --output 02_executed.ipynb
jupyter nbconvert --to notebook --execute 03_summarization_and_similarity.ipynb --output 03_executed.ipynb
jupyter nbconvert --to notebook --execute 04_error_analysis.ipynb --output 04_executed.ipynb
jupyter nbconvert --to notebook --execute 05_demo.ipynb --output 05_executed.ipynb
```
For notebooks 01–04, successful execution requires the real dataset and outputs from the preceding notebook. The demo needs the saved models and processed data. `05_demo.ipynb` starts Gradio with `share=True`; do not publish the link beyond the presentation team.

## Important
The project ZIP intentionally excludes raw data. Do not treat a synthetic test as an authentic result. Run all notebooks from a clean runtime before submission and save the real result tables/figures.

# Electronic Market Customer Purchasing Analysis & Preprocessing Pipeline

This repository hosts a set of modular datasets cleaning, exploratory analysis, and data crawling pipelines. The codebase has been restructured to meet production standards, packaging interactive Jupyter notebooks under `notebooks/` and reusable python helper modules under `src/`.

---

## 📂 Repository Structure

The project directory is structured as follows:

```text
├── data/
│   ├── raw/                 # Raw/source datasets (e.g. Movies.csv, sales, exchange rates)
│   └── processed/           # Processed and clean datasets ready for analytics
├── notebooks/               # Interactive Jupyter notebooks for analysis
│   ├── 01_crawl_exchange_rates.ipynb  # Daily EUR/USD exchange rate fetching
│   ├── 02_clean_electronic_sales.ipynb # Binary mapping for loyalty customer sales
│   └── 03_eda_movies.ipynb            # Post-2000 English movie genres parsing
├── src/                     # Reusable production-ready Python package
│   ├── __init__.py          # Package definitions
│   ├── crawler.py           # Alpha Vantage API wrapper
│   └── cleaning.py          # Data cleaning functions for movies & sales
├── .gitignore               # Ignored cache, checkpoints, and CSV files
├── README.md                # Project documentation (this file)
└── requirements.txt         # Project dependencies
```

---

## 🚀 Setup Instructions

### 1. Prerequisites
Make sure you have Python 3.8+ installed on your system.

### 2. Install Dependencies
Clone the repository and install all required python libraries using `pip`:

```bash
pip install -r requirements.txt
```

---

## 🛠️ Usage

### Running Jupyter Notebooks
Start the Jupyter Notebook server:
```bash
jupyter notebook
```
Navigate to the `notebooks/` folder and run the scripts in order:
1. `01_crawl_exchange_rates.ipynb`: Fetches current EUR/USD rates and outputs to `data/raw/eur_usd_rates.csv`.
2. `02_clean_electronic_sales.ipynb`: Takes raw sales data `data/raw/Electronic_sales_Sep2023-Sep2024.csv` and outputs mapped results to `data/processed/Electronic_sales_Sep2023-Sep2024_modified.csv`.
3. `03_eda_movies.ipynb`: Takes `data/raw/Movies.csv` and produces structured `data/processed/Movies2000.csv` and exploded genres list `data/processed/MoviesGenre.csv`.

### Using Modular Source Code
You can also run the modules directly, or import the cleaning functions into your own python workflows.

**Run crawler script:**
```bash
python -m src.crawler
```

**Import helper scripts in Python:**
```python
from src.cleaning import clean_loyalty_member, filter_and_clean_movies

# Clean the sales dataset
clean_loyalty_member(
    input_path="data/raw/Electronic_sales_Sep2023-Sep2024.csv",
    output_path="data/processed/Electronic_sales_Sep2023-Sep2024_modified.csv"
)
```

---

## 📦 Git Commands to Publish

To initialize Git and publish this repository to the remote origin, execute the following commands in the project root:

```bash
# Initialize git repository
git init

# Rename default branch to main
git branch -M main

# Add files (excluding files listed in .gitignore)
git add .

# Create initial commit
git commit -m "feat: restructure project into production-ready data science layout"

# Link to GitHub remote repository
git remote add origin https://github.com/jerrygiahuy/electronic-market-customer-purchasing-analysis.git

# Push changes to Github main branch
git push -u origin main
```
# electronic-market-customer-purchasing-analysis
# electronic-market-customer-purchasing-analysis
# electronic-market-customer-purchasing-analysis
# electronic-market-customer-purchasing-analysis
# electronic-market-customer-purchasing-analysis

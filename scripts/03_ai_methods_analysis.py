"""Analyze AI paradigms, algorithms, and learning setups."""

import pandas as pd
from pathlib import Path
from _utils import count_multi_value_column, parse_multi_value, save_csv

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ALGORITHM_CATEGORIES = {
    "Random Forest/Tree-based": ["Random Forest", "Decision Tree", "XGBoost", "Gradient Boosting", "AdaBoost", "LightGBM"],
    "Logistic/Linear Regression": ["Logistic Regression", "Linear Regression", "Ridge", "LASSO"],
    "SVM": ["SVM", "Support Vector"],
    "Neural Networks/Deep Learning": ["Neural Network", "CNN", "RNN", "LSTM", "MLP", "Transformer"],
    "Naive Bayes": ["Naive Bayes", "Bayesian"],
    "K-Nearest Neighbors": ["KNN", "K-Nearest"],
    "LLM/Generative": ["GPT", "BERT", "LLM", "Language Model", "ChatGPT"],
}


def main():
    df = pd.read_excel(DATA_DIR / "extracted_studies.xlsx")
    n = len(df)
    print(f"Loaded {n} studies")

    # AI paradigms
    paradigm_counts = count_multi_value_column(df["AI Paradigm"])
    paradigm_df = pd.DataFrame(paradigm_counts.most_common(), columns=["AI_Paradigm", "Count"])
    paradigm_df["Percentage"] = (paradigm_df["Count"] / n * 100).round(1)
    save_csv(paradigm_df, OUTPUT_DIR / "ai_paradigm_distribution.csv")

    # Algorithms
    alg_counts = count_multi_value_column(df["Algorithms"])
    alg_df = pd.DataFrame(alg_counts.most_common(), columns=["Algorithm", "Count"])
    alg_df["Percentage"] = (alg_df["Count"] / n * 100).round(1)
    save_csv(alg_df, OUTPUT_DIR / "algorithm_distribution.csv")

    # Learning setups
    learning_counts = count_multi_value_column(df["Learning Setup"])
    learning_df = pd.DataFrame(learning_counts.most_common(), columns=["Learning_Setup", "Count"])
    learning_df["Percentage"] = (learning_df["Count"] / n * 100).round(1)
    save_csv(learning_df, OUTPUT_DIR / "learning_setup_distribution.csv")

    # Paradigm by year
    rows = []
    for _, row in df.iterrows():
        for p in parse_multi_value(row["AI Paradigm"]):
            rows.append({"Year": row["Publication Year"], "Paradigm": p})
    if rows:
        crosstab = pd.crosstab(pd.DataFrame(rows)["Year"], pd.DataFrame(rows)["Paradigm"])
        crosstab.to_csv(OUTPUT_DIR / "ai_paradigm_by_year.csv")

    # Algorithm categories
    categorized = set()
    cat_counts = {}
    for cat, keywords in ALGORITHM_CATEGORIES.items():
        count = 0
        for alg, c in alg_counts.items():
            if alg not in categorized and any(kw.lower() in alg.lower() for kw in keywords):
                count += c
                categorized.add(alg)
        cat_counts[cat] = count
    cat_counts["Other"] = sum(c for a, c in alg_counts.items() if a not in categorized)
    cat_df = pd.DataFrame([(k, v) for k, v in cat_counts.items() if v > 0], columns=["Category", "Count"])
    cat_df = cat_df.sort_values("Count", ascending=False)
    save_csv(cat_df, OUTPUT_DIR / "algorithm_categories.csv")

    print("Done. Output in output/tables/")


if __name__ == "__main__":
    main()

import streamlit as st, pandas as pd
from pathlib import Path
from src.evaluation.evaluate_dataset import load_records
from src.matching.match_engine import run_matching


def main_page(path: Path) -> None:
    st.title("Matching Results")
    records = run_matching(load_records(path))
    df = pd.DataFrame(records)
    if df.empty:
        st.info("No matching results found.")
        return
    df["missing_fields"] = df["missing_fields"].str.join(", ")
    df['conflicting_fields'] = df['conflicting_fields'].str.join(", ")
    table = df.drop(columns = ["reasons"])
    choice = st.selectbox("Category", options=["All"]+sorted(df['category'].unique()))
    if choice == "All":
        filtered = table
    else:
        filtered = table[table['category'] == choice]
    st.write(f"Pairs shown: {len(filtered)}")
    st.dataframe(filtered, width="stretch")
        


if __name__ == "__main__":
    main_page(Path(r"data/labelled/records.csv"))
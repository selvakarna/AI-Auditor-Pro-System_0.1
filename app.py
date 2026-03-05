import streamlit as st
import pandas as pd
from document_extractor import *

st.title("AI Auditor Pro")

uploaded_files = st.file_uploader(
    "Upload Financial Documents",
    type=["pdf","jpg","png"],
    accept_multiple_files=True
)

results = []

if st.button("Analyze Documents"):

    for file in uploaded_files:

        if file.type == "application/pdf":
            text = extract_text_from_pdf(file)

        else:
            text = extract_text_from_image(file)

        data = extract_financial_fields(text)

        results.append(data)

    df = pd.DataFrame(results)

    st.subheader("Extracted Data")

    st.dataframe(df)

    st.download_button(
        "Download Report",
        df.to_csv(index=False),
        file_name="auditor_report.csv"
    )

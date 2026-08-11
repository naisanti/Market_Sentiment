import pandas as pd
import os
from src.config import OUTPUT_DIR

OUTPUT_FILE = os.path.join(OUTPUT_DIR, "Output_Market_Sentiment.xlsx")

def export_results(df_registry, df_companies):
    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        df_registry.to_excel(writer, sheet_name="Registry Output", index=False)
        df_companies.to_excel(writer, sheet_name="Companies Output", index=False)

    print(f"\n✅ Output file generated: {OUTPUT_FILE}")

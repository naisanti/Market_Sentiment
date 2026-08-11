from ib_insync import IB
import pandas as pd
from src.config import (
    INPUT_PATH, MASTER_SHEET, STATUS_COL, PENDING_VAL,
    TWS_HOST, TWS_PORT, TWS_CLIENT_ID
)
from src.registry import process_registry
from src.companies import process_companies
from src.exporter import export_results

def main():
    print("📂 Loading master sheet...")
    df_master = pd.read_excel(INPUT_PATH, sheet_name=MASTER_SHEET)

    df_pending = df_master[df_master[STATUS_COL].astype(str).str.strip() == PENDING_VAL].copy()

    if df_pending.empty:
        print("ℹ️ No pending records found.")
        return

    print(f"🔎 Found {len(df_pending)} pending row(s).\n")

    ib = IB()
    ib.connect(TWS_HOST, TWS_PORT, clientId=TWS_CLIENT_ID)

    try:
        print("── Running Registry process ──────────────────────")
        df_registry = process_registry(ib, df_pending)

        print("\n── Running Companies process ─────────────────────")
        df_companies = process_companies(ib, df_pending)

        print("\n── Exporting results ─────────────────────────────")
        export_results(df_registry, df_companies)

    finally:
        ib.disconnect()
        print("🔌 Logged out from TWS.")

if __name__ == "__main__":
    main()

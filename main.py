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
    print("📂 Leyendo base maestra...")
    df_master = pd.read_excel(INPUT_PATH, sheet_name=MASTER_SHEET)

    df_pending = df_master[df_master[STATUS_COL].astype(str).str.strip() == PENDING_VAL].copy()

    if df_pending.empty:
        print("ℹ️ No hay registros con Status='Pending'.")
        return

    print(f"🔎 {len(df_pending)} fila(s) encontradas.\n")

    ib = IB()
    ib.connect(TWS_HOST, TWS_PORT, clientId=TWS_CLIENT_ID)

    try:
        print("── Procesando Registry ──────────────────────")
        df_registry = process_registry(ib, df_pending)

        print("\n── Procesando Companies ─────────────────────")
        df_companies = process_companies(ib, df_pending)

        print("\n── Exportando resultados ────────────────────")
        export_results(df_registry, df_companies)

    finally:
        ib.disconnect()
        print("🔌 Desconectado de TWS.")

if __name__ == "__main__":
    main()

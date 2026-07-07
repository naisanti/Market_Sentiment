from ib_insync import Stock
import pandas as pd

def get_ibkr_info(ib, ticker):
    try:
        contract = Stock(ticker, "SMART", "USD")
        ib.qualifyContracts(contract)
        details_list = ib.reqContractDetails(contract)

        if not details_list:
            raise ValueError("No details found.")

        d = details_list[0]
        return {
            "Ticker": d.contract.symbol,
            "Company Name": d.longName or "",
            "Sector": d.industry or "",
            "Category": d.category or "N/A",
            "Subcategory": d.subcategory or "N/A",
        }
    except Exception as e:
        print(f"  ⚠️ Error Companies {ticker}: {e}")
        return {"Ticker": ticker, "Company Name": "", "Sector": "", "Category": "", "Subcategory": ""}

def process_companies(ib, df_pending):
    tickers = df_pending["Ticker"].dropna().unique()
    results = []

    for ticker in tickers:
        print(f"  [Companies] {ticker}")
        results.append(get_ibkr_info(ib, ticker))

    return pd.DataFrame(results)

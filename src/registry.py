import pandas as pd
from ib_insync import Stock, util
from src.utils import (
    fmt_posix, fmt_ib, vol_stats, price_stats,
    get_session_mask, fetch_1min
)
from src.config import HRS

def process_registry(ib, df_pending):
    results = []

    for _, row in df_pending.iterrows():
        ticker = row["Ticker"]
        try:
            search_date = str(row["Date"].date())
            prev_date = str(row["Previous Date"].date())
            entry_time_str = row["Entry Time"].strftime("%H:%M:%S")

            print(f"  [Registry] {ticker} | {search_date}")

            contract = Stock(ticker, "SMART", "USD")

            bars_t1 = fetch_1min(ib, contract, search_date)
            bars_prev = fetch_1min(ib, contract, prev_date)

            entry_time = fmt_posix(search_date, entry_time_str)
            hist_entry = bars_t1[bars_t1.index <= entry_time]

            typical_price = (hist_entry["high"] + hist_entry["low"] + hist_entry["close"]) / 3
            vwap_entry = (typical_price * hist_entry["volume"]).sum() / hist_entry["volume"].sum()

            hist_90d = ib.reqHistoricalData(
                contract,
                endDateTime=fmt_ib(fmt_posix(prev_date, HRS["AH_close"])),
                durationStr="3 M",
                barSizeSetting="1 day",
                whatToShow="TRADES",
                useRTH=False,
                formatDate=1,
            )
            df_90d = util.df(hist_90d)
            df_90d["date"] = pd.to_datetime(df_90d["date"])

            vol_avg = df_90d["volume"].mean() * 100
            vol_pd_arr = df_90d.loc[
                df_90d["date"].dt.strftime("%Y-%m-%d") == prev_date, "volume"
            ].values * 100
            volume_pd = vol_pd_arr[0] if len(vol_pd_arr) > 0 else None

            result = {
                "Ticker": ticker,
                "Date": search_date,
                "Avg Volume": vol_avg,
                "Volume": vol_stats(bars_t1),
                "PM Volume": vol_stats(bars_t1[get_session_mask(bars_t1, search_date, HRS["PM_open"], HRS["PM_close"])]),
                "PD Volume": volume_pd,
                "Time 1 Volume": vol_stats(hist_entry),
                "VWAP": vwap_entry,
            }

            for session in ["TH", "AH"]:
                mask = get_session_mask(bars_prev, prev_date, HRS[f"{session}_open"], HRS[f"{session}_close"])
                session_df = bars_prev[mask]
                if not session_df.empty:
                    for k, v in price_stats(session_df).items():
                        result[f"Price_{k}_{session}_PREV"] = v

            for session in ["PM", "TH", "AH"]:
                mask = get_session_mask(bars_t1, search_date, HRS[f"{session}_open"], HRS[f"{session}_close"])
                session_df = bars_t1[mask]
                if not session_df.empty:
                    for k, v in price_stats(session_df).items():
                        result[f"Price_{k}_{session}_T1"] = v

        except Exception as e:
            print(f"  ⚠️ Error Registry {ticker}: {e}")
            result = {"Ticker": ticker, "Date": row.get("Date", ""), "Error": str(e)}

        results.append(result)

    return pd.DataFrame(results)

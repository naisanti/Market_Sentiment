import pandas as pd
from ib_insync import util
from src.config import HRS

def fmt_posix(date_str, time_str):
    return pd.to_datetime(f"{date_str} {time_str}").tz_localize("US/Eastern")

def fmt_ib(ts):
    return ts.strftime("%Y%m%d %H:%M:%S")

def vol_stats(df):
    return df["volume"].sum() * 100

def price_stats(df):
    return {
        "High": df["high"].max(),
        "Low": df["low"].min(),
        "Open": df["open"].iloc[0],
        "Close": df["close"].iloc[-1],
    }

def get_session_mask(df, date_str, start_str, end_str):
    start = fmt_posix(date_str, start_str)
    end = fmt_posix(date_str, end_str)
    return (df.index >= start) & (df.index <= end)

def localize_df(df):
    df.index = pd.to_datetime(df["date"])
    if df.index.tz is None:
        df.index = df.index.tz_localize("US/Eastern")
    else:
        df.index = df.index.tz_convert("US/Eastern")
    return df

def fetch_1min(ib, contract, date_str):
    end_time = fmt_ib(fmt_posix(date_str, HRS["AH_close"]))
    bars = ib.reqHistoricalData(
        contract,
        endDateTime=end_time,
        durationStr="1 D",
        barSizeSetting="1 min",
        whatToShow="TRADES",
        useRTH=False,
        formatDate=1,
        keepUpToDate=False,
    )
    return localize_df(util.df(bars))

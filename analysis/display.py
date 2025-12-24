# analysis/display.py

import pandas as pd


def format_currency_usd(x: float) -> str:
    return f"${x:,.2f}"


def format_currency_idr(x: float) -> str:
    return f"Rp {x:,.0f}".replace(",", ".")


def format_summary(summary: dict, currency="USD") -> dict:
    if currency == "USD":
        fmt = lambda x: f"${x:,.2f}"
    elif currency == "IDR":
        fmt = lambda x: f"Rp {x:,.0f}".replace(",", ".")
    else:
        raise ValueError("Unsupported currency")

    return {
        "Backtest Period": f"{summary['start_date'].date()} → {summary['end_date'].date()}",
        "Initial Balance": fmt(summary["initial_balance"]),
        "Final Balance": fmt(summary["final_balance"]),
        "Total PnL": fmt(summary["total_pnl"]),
        "Return (%)": f"{summary['return_pct'] * 100:.2f}%",
        "Total Trades": summary["total_trades"],
    }


def format_trade_log(trade_log: pd.DataFrame, currency: str = "USD") -> pd.DataFrame:
    """
    Return COPY of trade_log with formatted pnl & balance.
    Does NOT modify original DataFrame.
    """
    df = trade_log.copy()

    if currency == "USD":
        df["pnl_fmt"] = df["pnl"].apply(format_currency_usd)
        df["balance_fmt"] = df["balance"].apply(format_currency_usd)
    elif currency == "IDR":
        df["pnl_fmt"] = df["pnl"].apply(format_currency_idr)
        df["balance_fmt"] = df["balance"].apply(format_currency_idr)
    else:
        raise ValueError("Unsupported currency")

    return df[
        [
            "open_time",
            "close_time",
            "direction",
            "result",
            "pnl_fmt",
            "balance_fmt",
        ]
    ]

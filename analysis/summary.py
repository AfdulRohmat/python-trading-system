# analysis/summary.py

import pandas as pd


def build_performance_summary(trade_log: pd.DataFrame, initial_balance: float) -> dict:
    start_date = trade_log["open_time"].min()
    end_date = trade_log["close_time"].max()
    final_balance = trade_log["balance"].iloc[-1]
    total_pnl = final_balance - initial_balance
    return_pct = total_pnl / initial_balance

    return {
        "start_date": start_date,
        "end_date": end_date,
        "initial_balance": initial_balance,
        "final_balance": final_balance,
        "total_pnl": total_pnl,
        "return_pct": return_pct,
        "total_trades": len(trade_log),
    }

import pandas as pd
import numpy as np


class MetricsAnalyzer:

    @staticmethod
    def compute_basic(trades: pd.DataFrame) -> dict:
        total = len(trades)
        wins = trades[trades["result"] == "WIN"]
        losses = trades[trades["result"] == "LOSS"]

        win_rate = len(wins) / total if total > 0 else 0
        avg_win = wins["pnl"].mean() if not wins.empty else 0
        avg_loss = losses["pnl"].mean() if not losses.empty else 0

        expectancy = win_rate * avg_win + (1 - win_rate) * avg_loss if total > 0 else 0

        return {
            "total_trades": total,
            "win_rate": win_rate,
            "avg_win": avg_win,
            "avg_loss": avg_loss,
            "expectancy": expectancy,
        }

    @staticmethod
    def equity_curve(trades: pd.DataFrame, initial_balance: float) -> pd.DataFrame:
        equity = [initial_balance]
        for pnl in trades["pnl"]:
            equity.append(equity[-1] + pnl)

        curve = pd.DataFrame({"trade_index": range(len(equity)), "equity": equity})
        return curve

    @staticmethod
    def max_drawdown(equity_curve: pd.DataFrame) -> float:
        equity = equity_curve["equity"]
        peak = equity.expanding().max()
        drawdown = equity - peak
        return drawdown.min()

    @staticmethod
    def max_drawdown_pct(equity_curve: pd.DataFrame) -> float:
        equity = equity_curve["equity"]
        peak = equity.expanding().max()
        dd_pct = (equity - peak) / peak
        return dd_pct.min()

    @staticmethod
    def losing_streak(trades: pd.DataFrame) -> int:
        streak = 0
        max_streak = 0

        for result in trades["result"]:
            if result == "LOSS":
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 0

        return max_streak

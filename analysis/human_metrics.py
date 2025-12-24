# analysis/human_metrics.py


def humanize_performance(metrics: dict, currency_fmt) -> dict:
    return {
        "Total Trades": f"{metrics['total_trades']} trades during backtest period",
        "Win Rate": f"{metrics['win_rate'] * 100:.2f}% "
        f"(≈ {round(metrics['win_rate'] * 10)}/10 winning trades)",
        "Average Win": f"{currency_fmt(metrics['avg_win'])} " f"per winning trade",
        "Average Loss": f"{currency_fmt(metrics['avg_loss'])} " f"per losing trade",
        "Expectancy": f"{currency_fmt(metrics['expectancy'])} "
        f"per trade (EDGE {'POSITIVE' if metrics['expectancy'] > 0 else 'NEGATIVE'})",
    }


def humanize_risk(risk_metrics: dict, currency_fmt) -> dict:
    return {
        "Max Drawdown": f"{currency_fmt(risk_metrics['max_dd'])} "
        f"(deepest loss from peak balance)",
        "Max Drawdown (%)": f"{risk_metrics['max_dd_pct'] * 100:.2f}% ",
        "Max Losing Streak": f"{risk_metrics['losing_streak']} consecutive losing trades",
    }

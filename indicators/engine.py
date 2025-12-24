import pandas as pd
import ta


class IndicatorEngine:
    """
    Pure indicator computation.
    No trading logic allowed here.
    """

    @staticmethod
    def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()

        # ===== TREND =====
        df["ema_50"] = ta.trend.EMAIndicator(
            close=df["close"], window=50
        ).ema_indicator()

        df["ema_200"] = ta.trend.EMAIndicator(
            close=df["close"], window=200
        ).ema_indicator()

        # ===== MOMENTUM =====
        df["rsi_14"] = ta.momentum.RSIIndicator(close=df["close"], window=14).rsi()

        df["cci_20"] = ta.trend.CCIIndicator(
            high=df["high"], low=df["low"], close=df["close"], window=20
        ).cci()

        # ===== VOLATILITY =====
        df["atr_14"] = ta.volatility.AverageTrueRange(
            high=df["high"], low=df["low"], close=df["close"], window=14
        ).average_true_range()

        # Cleanup
        df.dropna(inplace=True)

        return df

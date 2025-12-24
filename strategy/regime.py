import pandas as pd
import numpy as np


class MarketRegimeDetector:
    """
    Determine market regime based on HTF indicators.
    """

    EMA_DISTANCE_THRESHOLD = 0.001  # 0.1%
    RSI_BULL = 55
    RSI_BEAR = 45

    @staticmethod
    def ema_slope(series: pd.Series, lookback: int = 5) -> float:
        """
        Simple slope approximation: delta over lookback.
        """
        if len(series) < lookback + 1:
            return 0.0
        return series.iloc[-1] - series.iloc[-lookback - 1]

    @classmethod
    def detect(cls, df: pd.DataFrame) -> pd.Series:
        regimes = []

        for i in range(len(df)):
            row = df.iloc[i]

            ema50 = row["ema_50"]
            ema200 = row["ema_200"]
            rsi = row["rsi_14"]

            # safety
            if pd.isna(ema50) or pd.isna(ema200) or pd.isna(rsi):
                regimes.append("NO_TRADE")
                continue

            ema_dist = abs(ema50 - ema200) / ema200
            slope = cls.ema_slope(df["ema_50"][: i + 1])

            # RANGE
            if (
                ema_dist < cls.EMA_DISTANCE_THRESHOLD
                and cls.RSI_BEAR < rsi < cls.RSI_BULL
            ):
                regimes.append("RANGE")
                continue

            # TREND BULL
            if ema50 > ema200 and rsi >= cls.RSI_BULL and slope > 0:
                regimes.append("TREND_BULL")
                continue

            # TREND BEAR
            if ema50 < ema200 and rsi <= cls.RSI_BEAR and slope < 0:
                regimes.append("TREND_BEAR")
                continue

            regimes.append("NO_TRADE")

        return pd.Series(regimes, index=df.index, name="regime")

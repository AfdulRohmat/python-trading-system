import pandas as pd
import numpy as np


class MarketRegimeDetector:
    """
    Determine market regime based on HTF indicators.
    """

    EMA_DISTANCE_THRESHOLD = 0.003   # 0.3%
    RSI_BULL = 52
    RSI_BEAR = 48
    SLOPE_LOOKBACK = 10

    @staticmethod
    def ema_slope(series: pd.Series, lookback: int) -> float:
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
            atr = row["atr_14"]

            # safety
            if pd.isna(ema50) or pd.isna(ema200) or pd.isna(rsi):
                regimes.append("NO_TRADE")
                continue

            ema_dist = abs(ema50 - ema200) / ema200
            slope = cls.ema_slope(df["ema_50"][: i + 1], cls.SLOPE_LOOKBACK)

            # RANGE (market compress)
            if ema_dist < cls.EMA_DISTANCE_THRESHOLD and cls.RSI_BEAR < rsi < cls.RSI_BULL:
                regimes.append("RANGE")
                continue

            # TREND BULL
            if ema50 > ema200 and rsi >= cls.RSI_BULL:
                if slope > 0:
                    regimes.append("TREND_BULL")
                else:
                    regimes.append("TREND_BULL_WEAK")
                continue

            # TREND BEAR
            if ema50 < ema200 and rsi <= cls.RSI_BEAR:
                if slope < 0:
                    regimes.append("TREND_BEAR")
                else:
                    regimes.append("TREND_BEAR_WEAK")
                continue

            # fallback → RANGE (BUKAN NO_TRADE)
            regimes.append("RANGE")

        return pd.Series(regimes, index=df.index, name="regime")

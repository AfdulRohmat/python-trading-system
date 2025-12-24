import pandas as pd


class EntrySignalEngine:
    """
    Generate entry signals based on regime, session, and indicators.
    """

    VALID_SESSIONS = {"LONDON", "OVERLAP_LONDON_NY", "NEW_YORK"}

    @staticmethod
    def cci_cross_up(prev, curr):
        return prev < 0 and curr > 0

    @staticmethod
    def cci_cross_down(prev, curr):
        return prev > 0 and curr < 0

    @classmethod
    def generate(cls, df: pd.DataFrame) -> pd.Series:
        signals = []

        for i in range(1, len(df)):
            row = df.iloc[i]
            prev = df.iloc[i - 1]

            signal = "NO_SIGNAL"

            # Session filter
            if row["session"] not in cls.VALID_SESSIONS:
                signals.append(signal)
                continue

            # ===== LONG =====
            if (
                row["regime"] == "TREND_BULL"
                and row["close"] > row["ema_50"]
                and prev["close"] < prev["ema_50"]
                and row["rsi_14"] > 50
                and cls.cci_cross_up(prev["cci_20"], row["cci_20"])
            ):
                signal = "LONG_SIGNAL"

            # ===== SHORT =====
            elif (
                row["regime"] == "TREND_BEAR"
                and row["close"] < row["ema_50"]
                and prev["close"] > prev["ema_50"]
                and row["rsi_14"] < 50
                and cls.cci_cross_down(prev["cci_20"], row["cci_20"])
            ):
                signal = "SHORT_SIGNAL"

            signals.append(signal)

        # pad first row
        signals.insert(0, "NO_SIGNAL")

        return pd.Series(signals, index=df.index, name="entry_signal")

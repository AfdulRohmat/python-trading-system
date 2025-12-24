import pandas as pd


class SessionTagger:
    """
    Tag market session based on UTC hour.
    """

    @staticmethod
    def tag(timestamp: pd.Timestamp) -> str:
        hour = timestamp.hour

        if 0 <= hour < 7:
            return "ASIA"
        elif 7 <= hour < 13:
            return "LONDON"
        elif 13 <= hour < 16:
            return "OVERLAP_LONDON_NY"
        elif 16 <= hour < 22:
            return "NEW_YORK"
        else:
            return "OFF_MARKET"

    @classmethod
    def apply(cls, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df["session"] = df["time"].apply(cls.tag)
        return df

import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime


class MT5Client:

    def __init__(self):
        if not mt5.initialize():
            raise RuntimeError("MT5 initialization failed")

    def get_rates(self, symbol, timeframe, start, end):
        tf_map = {"H1": mt5.TIMEFRAME_H1, "M15": mt5.TIMEFRAME_M15}

        rates = mt5.copy_rates_range(
            symbol,
            tf_map[timeframe],
            datetime.fromisoformat(start),
            datetime.fromisoformat(end),
        )

        if rates is None or len(rates) == 0:
            raise RuntimeError(
                f"No data returned from MT5 for {symbol} {timeframe} "
                f"({start} → {end})"
            )

        df = pd.DataFrame(rates)

        # Defensive check
        if "time" not in df.columns:
            raise RuntimeError(f"MT5 data malformed. Columns returned: {df.columns}")

        df["time"] = pd.to_datetime(df["time"], unit="s")
        return df

    def account_info(self):
        mt5.account_info()
        print(mt5.account_info())

    def shutdown(self):
        mt5.shutdown()
        print("MT5 shutdown completed.")

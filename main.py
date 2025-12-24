from core.mt5_client import MT5Client
from config.settings import SYMBOL, START_DATE, END_DATE
import pandas as pd
from indicators.engine import IndicatorEngine


def main():
    mt5 = MT5Client()

    df_h1 = mt5.get_rates(SYMBOL, "H1", START_DATE, END_DATE)
    df_m15 = mt5.get_rates(SYMBOL, "M15", START_DATE, END_DATE)

    df_h1.to_csv("data/raw/xauusd_h1.csv", index=False)
    df_m15.to_csv("data/raw/xauusd_m15.csv", index=False)

    mt5.shutdown()
    print("Data extraction completed.")

if __name__ == "__main__":
    main()

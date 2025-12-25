from .enums import ENTRY_LONG, ENTRY_SHORT, ENTRY_NONE

def early_entry(row, bias):
    atr = row["atr_14"]

    if bias == ENTRY_LONG:
        if (
            row["low"] <= row["ema_50"] + 0.5 * atr
            and row["close"] > row["ema_50"] - 0.3 * atr
        ):
            return ENTRY_LONG

    if bias == ENTRY_SHORT:
        if (
            row["high"] >= row["ema_50"] - 0.5 * atr
            and row["close"] < row["ema_50"] + 0.3 * atr
        ):
            return ENTRY_SHORT

    return ENTRY_NONE

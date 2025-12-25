from .enums import ENTRY_LONG, ENTRY_SHORT, ENTRY_NONE

def confirm_entry(row, prev_row, bias):
    atr = row["atr_14"]

    if bias == ENTRY_LONG:
        if (
            row["close"] > prev_row["high"]
            and (row["close"] - row["open"]) > 0.5 * atr
        ):
            return ENTRY_LONG

    if bias == ENTRY_SHORT:
        if (
            row["close"] < prev_row["low"]
            and (row["open"] - row["close"]) > 0.5 * atr
        ):
            return ENTRY_SHORT

    return ENTRY_NONE

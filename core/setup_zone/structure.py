from .enums import ZONE_LONG, ZONE_SHORT

def structure_is_valid(row, bias):
    """
    Struktur market masih sehat untuk bias tsb.
    ATR-based agar adaptif.
    """
    atr = row["atr_14"]

    if bias == ZONE_LONG:
        # Jangan terlalu jauh di bawah EMA 50
        if row["close"] < row["ema_50"] - 1.5 * atr:
            return False

    elif bias == ZONE_SHORT:
        if row["close"] > row["ema_50"] + 1.5 * atr:
            return False

    return True


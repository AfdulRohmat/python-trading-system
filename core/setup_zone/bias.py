from .enums import ZONE_LONG, ZONE_SHORT, ZONE_NONE

def get_bias(row):
    regime = row["regime"]

    if regime in ("TREND_BULL", "TREND_BULL_WEAK"):
        return ZONE_LONG
    elif regime in ("TREND_BEAR", "TREND_BEAR_WEAK"):
        return ZONE_SHORT
    return ZONE_NONE


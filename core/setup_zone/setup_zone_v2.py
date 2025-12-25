from .enums import ZONE_NONE
from .bias import get_bias
from .structure import structure_is_valid
from .volatility import volatility_ok

def build_setup_zone_v2(df):
    zone = ZONE_NONE
    zones = []

    for _, row in df.iterrows():

        bias = get_bias(row)

        # Regime tidak mendukung trade
        if bias == ZONE_NONE:
            zone = ZONE_NONE
            zones.append(zone)
            continue

        # Activation
        if zone == ZONE_NONE:
            if structure_is_valid(row, bias) and volatility_ok(row):
                zone = bias

        # Already active
        else:
            if not structure_is_valid(row, zone):
                zone = ZONE_NONE

        zones.append(zone)

    df["setup_zone_v2"] = zones
    return df

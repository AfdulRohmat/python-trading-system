def volatility_ok(row):
    """
    Soft filter.
    Sengaja longgar di v2 awal.
    """
    return row["atr_14"] > 0

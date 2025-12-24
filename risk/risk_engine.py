class RiskEngine:
    """
    Calculate SL, TP, position size.
    Does NOT execute trades.
    """

    RISK_PER_TRADE = 0.01
    RR_RATIO = 2.0
    ATR_MULTIPLIER = 1.5

    @classmethod
    def build_trade_plan(cls, balance: float, row: dict, direction: str) -> dict | None:

        entry = row["close"]
        atr = row["atr_14"]

        if atr <= 0:
            return None

        risk_amount = balance * cls.RISK_PER_TRADE
        sl_distance = atr * cls.ATR_MULTIPLIER

        if direction == "LONG":
            stop_loss = entry - sl_distance
            take_profit = entry + sl_distance * cls.RR_RATIO
        elif direction == "SHORT":
            stop_loss = entry + sl_distance
            take_profit = entry - sl_distance * cls.RR_RATIO
        else:
            return None

        position_size = risk_amount / sl_distance

        return {
            "direction": direction,
            "entry": entry,
            "stop_loss": stop_loss,
            "take_profit": take_profit,
            "risk_amount": risk_amount,
            "position_size": position_size,
            "rr": cls.RR_RATIO,
        }

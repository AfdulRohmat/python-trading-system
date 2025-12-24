import pandas as pd
from datetime import date
from risk.risk_engine import RiskEngine


class BacktestEngine:

    def __init__(self, initial_balance: float):
        self.balance = initial_balance
        self.initial_balance = initial_balance
        self.open_trade = None
        self.trade_log = []

        self.current_day = None
        self.daily_trade_count = 0
        self.daily_loss = 0.0

    def _reset_daily_limits(self, candle_time):
        trade_day = candle_time.date()
        if self.current_day != trade_day:
            self.current_day = trade_day
            self.daily_trade_count = 0
            self.daily_loss = 0.0

    def _can_trade_today(self):
        if self.daily_trade_count >= 2:
            return False
        if self.daily_loss >= self.initial_balance * 0.02:
            return False
        return True

    def run(self, df: pd.DataFrame):
        for i in range(len(df)):
            row = df.iloc[i]
            self._reset_daily_limits(row["time"])

            # ===== MONITOR OPEN TRADE =====
            if self.open_trade:
                if self._check_exit(row):
                    continue

            # ===== ENTRY =====
            if not self.open_trade and row["entry_signal"] != "NO_SIGNAL":
                if not self._can_trade_today():
                    continue

                direction = "LONG" if row["entry_signal"] == "LONG_SIGNAL" else "SHORT"

                trade_plan = RiskEngine.build_trade_plan(
                    balance=self.balance, row=row, direction=direction
                )

                if trade_plan:
                    self._open_trade(row, trade_plan)

        return pd.DataFrame(self.trade_log)

    def _open_trade(self, row, plan):
        self.open_trade = {
            **plan,
            "open_time": row["time"],
            "entry_price": plan["entry"],
        }
        self.daily_trade_count += 1

    def _check_exit(self, row):
        trade = self.open_trade
        exit_price = None
        result = None

        # LONG
        if trade["direction"] == "LONG":
            if row["low"] <= trade["stop_loss"]:
                exit_price = trade["stop_loss"]
                result = "LOSS"
            elif row["high"] >= trade["take_profit"]:
                exit_price = trade["take_profit"]
                result = "WIN"

        # SHORT
        if trade["direction"] == "SHORT":
            if row["high"] >= trade["stop_loss"]:
                exit_price = trade["stop_loss"]
                result = "LOSS"
            elif row["low"] <= trade["take_profit"]:
                exit_price = trade["take_profit"]
                result = "WIN"

        if result:
            self._close_trade(row, exit_price, result)
            return True

        return False

    def _close_trade(self, row, exit_price, result):
        trade = self.open_trade
        risk = trade["risk_amount"]

        pnl = risk * trade["rr"] if result == "WIN" else -risk

        self.balance += pnl
        if pnl < 0:
            self.daily_loss += abs(pnl)

        self.trade_log.append(
            {
                "open_time": trade["open_time"],
                "close_time": row["time"],
                "direction": trade["direction"],
                "entry": trade["entry_price"],
                "exit": exit_price,
                "result": result,
                "pnl": pnl,
                "balance": self.balance,
            }
        )

        self.open_trade = None

from .state import EntryState
from .early_entry import early_entry
from .confirm_entry import confirm_entry
from .enums import ENTRY_NONE

def run_entry_v2(df_m15):
    state = EntryState()
    entries = [0]

    for i in range(1, len(df_m15)):
        row = df_m15.iloc[i]
        prev = df_m15.iloc[i - 1]

        bias = row["setup_zone_v2"]

        # setup zone mati → reset
        if bias == 0:
            state.reset()
            entries.append(ENTRY_NONE)
            continue

        # new zone
        if bias != state.current_zone:
            state.current_zone = bias
            state.attempt = 0

        signal = ENTRY_NONE

        # Attempt #1 → early
        if state.attempt == 0:
            signal = early_entry(row, bias)
            if signal != ENTRY_NONE:
                state.attempt += 1

        # Attempt #2 → confirmation
        elif state.attempt == 1:
            signal = confirm_entry(row, prev, bias)
            if signal != ENTRY_NONE:
                state.attempt += 1

        entries.append(signal)

    df_m15["entry_signal_v2"] = entries
    return df_m15

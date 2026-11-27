# run the scanner from the command line

import sys
from .config import Config
from .services import get_data, check_signal, make_spread


def run(ticker: str) -> None:
    cfg = Config()
    df = get_data(ticker, cfg.days)
    signal = check_signal(ticker, df, cfg)
    spread = make_spread(signal, cfg)

    print(f"Ticker:     {signal.ticker}")
    print(f"Bias:       {signal.bias}")
    print(f"Close:      {signal.close:.2f}")
    print(f"Vol ratio:  {signal.volume_ratio}")
    print(f"Note:       {signal.note}")
    print()

    if not spread:
        print("No spread suggested.")
        return

    print(f"Direction:  {spread.direction}")
    print(f"Strikes:    {spread.short_strike} / {spread.long_strike}")
    print(f"Credit:     ${spread.credit}")
    print(f"Max loss:   ${spread.max_loss}")
    print(f"OK:         {spread.ok}")
    if not spread.ok:
        print(f"Reason:     {spread.reason}")


if __name__ == "__main__":
    ticker = sys.argv[1] if len(sys.argv) > 1 else "AAPL"
    run(ticker)
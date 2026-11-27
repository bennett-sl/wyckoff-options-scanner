import pandas as pd
from wyckoff_scanner.config import Config
from wyckoff_scanner.services import check_signal, make_spread
from wyckoff_scanner.models import Signal


def test_bull_signal():
    data = {
        "High": [100] * 9 + [101],
        "Low": [95] * 9 + [96],
        "Close": [96] * 9 + [96.5],
        "Volume": [1000] * 9 + [2000],
    }
    df = pd.DataFrame(data)
    cfg = Config(volume_spike=0.8)
    sig = check_signal("TEST", df, cfg)
    assert sig.bias == "bull"


def test_spread_risk_check():
    cfg = Config(max_loss=100)
    sig = Signal("TEST", "bull", 100.0, 2.0, "test")
    spread = make_spread(sig, cfg)
    assert spread is not None
    assert spread.ok is False
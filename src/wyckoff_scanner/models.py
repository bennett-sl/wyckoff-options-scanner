# simple data classes

from dataclasses import dataclass
from typing import Optional


@dataclass
class Signal:
    ticker: str
    bias: str          # "bull" or "bear" or "none"
    close: float
    volume_ratio: float
    note: str


@dataclass
class Spread:
    direction: str     # "bull_put" or "bear_call"
    short_strike: float
    long_strike: float
    credit: float
    max_loss: float
    ok: bool
    reason: Optional[str] = None
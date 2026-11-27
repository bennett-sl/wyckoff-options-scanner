# basic settings

from dataclasses import dataclass


@dataclass
class Config:
    days: int = 30
    volume_spike: float = 0.8  # 0.8x average volume (tuned so examples show signals)
    max_loss: float = 400.0    # dollars
    multiplier: int = 100
    width: float = 5.0
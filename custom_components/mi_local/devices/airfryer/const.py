"""Constants for the air fryer device type."""
from __future__ import annotations

from datetime import timedelta

CONF_MODEL = "model"

MODEL_MAF07 = "careli.fryer.maf07"
MODEL_MAF02 = "careli.fryer.maf02"
MODEL_MAF05A = "careli.fryer.maf05a"
MODEL_MAF10A = "careli.fryer.maf10a"

# All four share the same MIoT mapping (see fryer.py).
SUPPORTED_MODELS: dict[str, str] = {
    MODEL_MAF07: "Mi Smart Air Fryer Global",
    MODEL_MAF02: "Mi Smart Air Fryer Global (antiguo)",
    MODEL_MAF05A: "Mi Smart Air Fryer EU",
    MODEL_MAF10A: "Mi Smart Air Fryer EU 6.5L",
}

SCAN_INTERVAL_IDLE = timedelta(seconds=30)
SCAN_INTERVAL_ACTIVE = timedelta(seconds=5)

MIN_TARGET_TEMPERATURE = 40
MAX_TARGET_TEMPERATURE = 200
MIN_TARGET_TIME = 1
MAX_TARGET_TIME = 1440

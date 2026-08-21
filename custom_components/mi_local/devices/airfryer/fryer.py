"""Wrapper around python-miio's MiotDevice for the Xiaomi Air Fryer.

Covers the "careli" MIoT layout shared by maf07, maf02, maf05a and maf10a
(see CLAUDE.md). Models with a different layout (maf14, maf07d, maf15, v3)
are not supported by this mapping.
"""
from __future__ import annotations

import enum
from typing import Any

from miio import MiotDevice

MIOT_MAPPING: dict[str, dict[str, int]] = {
    "status": {"siid": 2, "piid": 1},
    "device_fault": {"siid": 2, "piid": 2},
    "target_time": {"siid": 2, "piid": 3},
    "target_temperature": {"siid": 2, "piid": 4},
    "left_time": {"siid": 2, "piid": 5},
    "recipe_id": {"siid": 3, "piid": 1},
    "work_time": {"siid": 3, "piid": 3},
    "work_temp": {"siid": 3, "piid": 4},
    "appoint_time": {"siid": 3, "piid": 5},
    "food_quanty": {"siid": 3, "piid": 6},
    "preheat_switch": {"siid": 3, "piid": 7},
    "appoint_time_left": {"siid": 3, "piid": 8},
    "turn_pot": {"siid": 3, "piid": 10},
    "start_cook": {"siid": 2, "aiid": 1},
    "cancel_cooking": {"siid": 2, "aiid": 2},
    "pause": {"siid": 2, "aiid": 3},
    "start_custom_cook": {"siid": 3, "aiid": 1},
    "resume_cooking": {"siid": 3, "aiid": 2},
}

# Shutdown, Standby, Cooked, Pause2 all count as "off".
STATUS_OFF_VALUES = (0, 1, 6, 9)


class Status(enum.Enum):
    """Operation status."""

    UNKNOWN = -1
    SHUTDOWN = 0
    STANDBY = 1
    PAUSE = 2
    APPOINTMENT = 3
    COOKING = 4
    PREHEAT = 5
    COOKED = 6
    PREHEAT_FINISH = 7
    PREHEAT_PAUSE = 8
    PAUSE2 = 9
    KEEPWARM = 10
    KEEPWARM_PAUSE = 11
    KEEPWARM_FINISH = 12
    CRISPY_ROAST = 13
    DEGREASE = 14


class DeviceFault(enum.Enum):
    """Device fault code."""

    UNKNOWN = -1
    NO_FAULTS = 0
    E1 = 1
    E2 = 2
    E3 = 3


class FoodQuantity(enum.Enum):
    """Amount of food loaded into the fryer."""

    UNKNOWN = -1
    NONE = 0
    SINGLE = 1
    DOUBLE = 2
    HALF = 3
    FULL = 4


class PreheatSwitch(enum.Enum):
    """Preheat toggle state."""

    UNKNOWN = -1
    UNSET = 0
    OFF = 1
    ON = 2


class TurnPot(enum.Enum):
    """Whether the pot needs to be flipped mid-cook."""

    UNKNOWN = -1
    NOT_NEEDED = 0
    SWITCH_OFF = 1
    NEEDED = 2


class FryerStatus:
    """Typed snapshot of the fryer's properties for a single poll."""

    def __init__(self, data: dict[str, Any]) -> None:
        self._data = data

    @property
    def status(self) -> Status:
        try:
            return Status(self._data["status"])
        except (KeyError, ValueError, TypeError):
            return Status.UNKNOWN

    @property
    def is_on(self) -> bool:
        return self._data.get("status") not in STATUS_OFF_VALUES

    @property
    def device_fault(self) -> DeviceFault:
        try:
            return DeviceFault(self._data["device_fault"])
        except (KeyError, ValueError, TypeError):
            return DeviceFault.UNKNOWN

    @property
    def target_time(self) -> int | None:
        return self._data.get("target_time")

    @property
    def target_temperature(self) -> int | None:
        return self._data.get("target_temperature")

    @property
    def left_time(self) -> int | None:
        return self._data.get("left_time")

    @property
    def appoint_time(self) -> int | None:
        return self._data.get("appoint_time")

    @property
    def appoint_time_left(self) -> int | None:
        return self._data.get("appoint_time_left")

    @property
    def food_quanty(self) -> FoodQuantity:
        try:
            return FoodQuantity(self._data["food_quanty"])
        except (KeyError, ValueError, TypeError):
            return FoodQuantity.UNKNOWN

    @property
    def preheat_switch(self) -> PreheatSwitch:
        try:
            return PreheatSwitch(self._data["preheat_switch"])
        except (KeyError, ValueError, TypeError):
            return PreheatSwitch.UNKNOWN

    @property
    def turn_pot(self) -> TurnPot:
        try:
            return TurnPot(self._data["turn_pot"])
        except (KeyError, ValueError, TypeError):
            return TurnPot.UNKNOWN


class FryerMiot(MiotDevice):
    """Local MIoT interface for the careli air fryer group."""

    mapping = MIOT_MAPPING

    def status(self) -> FryerStatus:
        """Read all properties in a single request."""
        return FryerStatus(
            {
                prop["did"]: prop["value"] if prop["code"] == 0 else None
                for prop in self.get_properties_for_mapping()
            }
        )

    def set_target_temperature(self, value: int) -> Any:
        return self.set_property("target_temperature", value)

    def set_target_time(self, value: int) -> Any:
        return self.set_property("target_time", value)

    def set_appoint_time(self, value: int) -> Any:
        return self.set_property("appoint_time", value)

    def set_food_quanty(self, value: int) -> Any:
        return self.set_property("food_quanty", value)

    def set_preheat_switch(self, value: int) -> Any:
        return self.set_property("preheat_switch", value)

    def start_cook(self) -> Any:
        return self.call_action("start_cook")

    def cancel_cooking(self) -> Any:
        return self.call_action("cancel_cooking")

    def pause(self) -> Any:
        return self.call_action("pause")

    def resume_cooking(self) -> Any:
        return self.call_action("resume_cooking")

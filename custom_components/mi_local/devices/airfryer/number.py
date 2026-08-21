"""Number entities for the air fryer device type."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from homeassistant.components.number import (
    NumberEntity,
    NumberEntityDescription,
    NumberMode,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfTemperature, UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from ...const import DOMAIN
from .const import (
    CONF_MODEL,
    MAX_TARGET_TEMPERATURE,
    MAX_TARGET_TIME,
    MIN_TARGET_TEMPERATURE,
    MIN_TARGET_TIME,
)
from .coordinator import FryerCoordinator
from .entity import FryerEntity
from .fryer import FryerMiot, FryerStatus


@dataclass(frozen=True, kw_only=True)
class FryerNumberDescription(NumberEntityDescription):
    """Describes an editable numeric air fryer property."""

    value_fn: Callable[[FryerStatus], float | None]
    set_fn: Callable[[FryerMiot, float], Any]


NUMBER_DESCRIPTIONS: tuple[FryerNumberDescription, ...] = (
    FryerNumberDescription(
        key="target_temperature",
        translation_key="target_temperature",
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        native_min_value=MIN_TARGET_TEMPERATURE,
        native_max_value=MAX_TARGET_TEMPERATURE,
        native_step=1,
        mode=NumberMode.BOX,
        icon="mdi:thermometer",
        value_fn=lambda status: status.target_temperature,
        set_fn=lambda device, value: device.set_target_temperature(int(value)),
    ),
    FryerNumberDescription(
        key="target_time",
        translation_key="target_time",
        native_unit_of_measurement=UnitOfTime.MINUTES,
        native_min_value=MIN_TARGET_TIME,
        native_max_value=MAX_TARGET_TIME,
        native_step=1,
        mode=NumberMode.BOX,
        icon="mdi:timer-outline",
        value_fn=lambda status: status.target_time,
        set_fn=lambda device, value: device.set_target_time(int(value)),
    ),
    FryerNumberDescription(
        key="appoint_time",
        translation_key="appoint_time",
        native_unit_of_measurement=UnitOfTime.MINUTES,
        native_min_value=MIN_TARGET_TIME,
        native_max_value=MAX_TARGET_TIME,
        native_step=1,
        mode=NumberMode.BOX,
        icon="mdi:clock-start",
        value_fn=lambda status: status.appoint_time,
        set_fn=lambda device, value: device.set_appoint_time(int(value)),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up number entities from a config entry."""
    coordinator: FryerCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        FryerNumber(coordinator, entry, description)
        for description in NUMBER_DESCRIPTIONS
    )


class FryerNumber(FryerEntity, NumberEntity):
    """Editable numeric property of the air fryer."""

    entity_description: FryerNumberDescription

    def __init__(
        self,
        coordinator: FryerCoordinator,
        entry: ConfigEntry,
        description: FryerNumberDescription,
    ) -> None:
        super().__init__(coordinator, entry.entry_id, entry.data[CONF_MODEL])
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_{description.key}"

    @property
    def native_value(self) -> float | None:
        return self.entity_description.value_fn(self.coordinator.data)

    async def async_set_native_value(self, value: float) -> None:
        await self.hass.async_add_executor_job(
            self.entity_description.set_fn, self.coordinator.device, value
        )
        await self.coordinator.async_request_refresh()

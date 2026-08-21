"""Sensor entities for the air fryer device type."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.const import UnitOfTemperature, UnitOfTime

from ...const import DOMAIN
from .const import CONF_MODEL
from .coordinator import FryerCoordinator
from .entity import FryerEntity
from .fryer import FryerStatus


@dataclass(frozen=True, kw_only=True)
class FryerSensorDescription(SensorEntityDescription):
    """Describes a read-only air fryer sensor."""

    value_fn: Callable[[FryerStatus], object]


SENSOR_DESCRIPTIONS: tuple[FryerSensorDescription, ...] = (
    FryerSensorDescription(
        key="status",
        translation_key="status",
        icon="mdi:pot-steam",
        value_fn=lambda status: status.status.name.lower(),
    ),
    FryerSensorDescription(
        key="left_time",
        translation_key="left_time",
        native_unit_of_measurement=UnitOfTime.MINUTES,
        icon="mdi:timer-outline",
        value_fn=lambda status: status.left_time,
    ),
    FryerSensorDescription(
        key="target_temperature",
        translation_key="target_temperature",
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        value_fn=lambda status: status.target_temperature,
    ),
    FryerSensorDescription(
        key="device_fault",
        translation_key="device_fault",
        icon="mdi:alert-circle-outline",
        value_fn=lambda status: status.device_fault.name.lower(),
    ),
    FryerSensorDescription(
        key="appoint_time_left",
        translation_key="appoint_time_left",
        native_unit_of_measurement=UnitOfTime.MINUTES,
        icon="mdi:clock-outline",
        value_fn=lambda status: status.appoint_time_left,
    ),
    FryerSensorDescription(
        key="turn_pot",
        translation_key="turn_pot",
        icon="mdi:rotate-3d-variant",
        value_fn=lambda status: status.turn_pot.name.lower(),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up sensor entities from a config entry."""
    coordinator: FryerCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        FryerSensor(coordinator, entry, description)
        for description in SENSOR_DESCRIPTIONS
    )


class FryerSensor(FryerEntity, SensorEntity):
    """Sensor exposing a single read-only air fryer property."""

    entity_description: FryerSensorDescription

    def __init__(
        self,
        coordinator: FryerCoordinator,
        entry: ConfigEntry,
        description: FryerSensorDescription,
    ) -> None:
        super().__init__(coordinator, entry.entry_id, entry.data[CONF_MODEL])
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_{description.key}"

    @property
    def native_value(self) -> object:
        return self.entity_description.value_fn(self.coordinator.data)

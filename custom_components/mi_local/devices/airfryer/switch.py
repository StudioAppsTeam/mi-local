"""Switch entities for the air fryer device type."""
from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from ...const import DOMAIN
from .const import CONF_MODEL
from .coordinator import FryerCoordinator
from .entity import FryerEntity
from .fryer import PreheatSwitch

COOK_DESCRIPTION = SwitchEntityDescription(
    key="cook",
    translation_key="cook",
    icon="mdi:pot-steam-outline",
)

PREHEAT_DESCRIPTION = SwitchEntityDescription(
    key="preheat",
    translation_key="preheat",
    icon="mdi:thermometer-alert",
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up switch entities from a config entry."""
    coordinator: FryerCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        [
            FryerCookSwitch(coordinator, entry),
            FryerPreheatSwitch(coordinator, entry),
        ]
    )


class FryerCookSwitch(FryerEntity, SwitchEntity):
    """Start or stop cooking."""

    entity_description = COOK_DESCRIPTION

    def __init__(self, coordinator: FryerCoordinator, entry: ConfigEntry) -> None:
        super().__init__(coordinator, entry.entry_id, entry.data[CONF_MODEL])
        self._attr_unique_id = f"{entry.entry_id}_{COOK_DESCRIPTION.key}"

    @property
    def is_on(self) -> bool:
        return self._resolve_optimistic(self.coordinator.data.is_on)

    async def async_turn_on(self, **kwargs: Any) -> None:
        self._set_optimistic(True)
        await self.coordinator.async_call(self.coordinator.device.start_cook)

    async def async_turn_off(self, **kwargs: Any) -> None:
        self._set_optimistic(False)
        await self.coordinator.async_call(self.coordinator.device.cancel_cooking)


class FryerPreheatSwitch(FryerEntity, SwitchEntity):
    """Enable or disable the preheat phase before cooking starts."""

    entity_description = PREHEAT_DESCRIPTION

    def __init__(self, coordinator: FryerCoordinator, entry: ConfigEntry) -> None:
        super().__init__(coordinator, entry.entry_id, entry.data[CONF_MODEL])
        self._attr_unique_id = f"{entry.entry_id}_{PREHEAT_DESCRIPTION.key}"

    @property
    def is_on(self) -> bool:
        real_value = self.coordinator.data.preheat_switch == PreheatSwitch.ON
        return self._resolve_optimistic(real_value)

    async def async_turn_on(self, **kwargs: Any) -> None:
        self._set_optimistic(True)
        await self.coordinator.async_call(
            self.coordinator.device.set_preheat_switch, PreheatSwitch.ON.value
        )

    async def async_turn_off(self, **kwargs: Any) -> None:
        self._set_optimistic(False)
        await self.coordinator.async_call(
            self.coordinator.device.set_preheat_switch, PreheatSwitch.OFF.value
        )

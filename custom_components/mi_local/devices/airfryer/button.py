"""Button entities for the air fryer device type."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from homeassistant.components.button import ButtonEntity, ButtonEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from ...const import DOMAIN
from .const import CONF_MODEL
from .coordinator import FryerCoordinator
from .entity import FryerEntity
from .fryer import FryerMiot


@dataclass(frozen=True, kw_only=True)
class FryerButtonDescription(ButtonEntityDescription):
    """Describes a momentary air fryer action."""

    press_fn: Callable[[FryerMiot], None]


BUTTON_DESCRIPTIONS: tuple[FryerButtonDescription, ...] = (
    FryerButtonDescription(
        key="pause",
        translation_key="pause",
        icon="mdi:pause",
        press_fn=lambda device: device.pause(),
    ),
    FryerButtonDescription(
        key="resume",
        translation_key="resume",
        icon="mdi:play",
        press_fn=lambda device: device.resume_cooking(),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up button entities from a config entry."""
    coordinator: FryerCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        FryerButton(coordinator, entry, description)
        for description in BUTTON_DESCRIPTIONS
    )


class FryerButton(FryerEntity, ButtonEntity):
    """Momentary action on the air fryer."""

    entity_description: FryerButtonDescription

    def __init__(
        self,
        coordinator: FryerCoordinator,
        entry: ConfigEntry,
        description: FryerButtonDescription,
    ) -> None:
        super().__init__(coordinator, entry.entry_id, entry.data[CONF_MODEL])
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_{description.key}"

    async def async_press(self) -> None:
        await self.hass.async_add_executor_job(
            self.entity_description.press_fn, self.coordinator.device
        )
        await self.coordinator.async_request_refresh()

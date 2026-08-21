"""Number platform dispatcher for the Mi Local integration."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import CONF_DEVICE_TYPE, DEVICE_TYPE_AIRFRYER


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Delegate number setup to the entry's device type."""
    if entry.data[CONF_DEVICE_TYPE] == DEVICE_TYPE_AIRFRYER:
        from .devices.airfryer.number import async_setup_entry as setup_airfryer

        await setup_airfryer(hass, entry, async_add_entities)

"""The Mi Local integration.

Setup delegates to the device type stored on the config entry: each device
type subpackage under devices/ builds and refreshes its own coordinator.
"""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .const import CONF_DEVICE_TYPE, DEVICE_TYPE_AIRFRYER, DOMAIN

PLATFORMS: list[Platform] = [
    Platform.SENSOR,
    Platform.NUMBER,
    Platform.SWITCH,
    Platform.BUTTON,
    Platform.SELECT,
]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up a Mi Local device from a config entry."""
    device_type = entry.data[CONF_DEVICE_TYPE]

    if device_type == DEVICE_TYPE_AIRFRYER:
        from .devices.airfryer import async_setup_coordinator

        coordinator = await async_setup_coordinator(hass, entry)
    else:
        raise ValueError(f"Unsupported device type: {device_type}")

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    unloaded = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unloaded:
        hass.data[DOMAIN].pop(entry.entry_id)
    return unloaded

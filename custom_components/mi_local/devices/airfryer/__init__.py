"""Air fryer device type: setup glue for the coordinator."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST, CONF_TOKEN
from homeassistant.core import HomeAssistant

from .coordinator import FryerCoordinator
from .fryer import FryerMiot


async def async_setup_coordinator(
    hass: HomeAssistant, entry: ConfigEntry
) -> FryerCoordinator:
    """Build the coordinator for an air fryer config entry and refresh it once."""
    device = FryerMiot(entry.data[CONF_HOST], entry.data[CONF_TOKEN])
    coordinator = FryerCoordinator(hass, device)
    await coordinator.async_config_entry_first_refresh()
    return coordinator

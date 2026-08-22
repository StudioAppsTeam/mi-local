"""DataUpdateCoordinator for the air fryer device type.

The key feature this integration provides over the cloud-based
hass-xiaomi-miot is immediate "unavailable" detection when the device is
switched off at the wall: a poll that fails to reach the device over LAN
raises UpdateFailed, which HA turns into entity unavailability.
"""
from __future__ import annotations

import asyncio
import logging
from typing import Any, Callable

from miio import DeviceException
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from ...const import DOMAIN
from .const import SCAN_INTERVAL
from .fryer import FryerMiot, FryerStatus

_LOGGER = logging.getLogger(__name__)

# The device doesn't apply a status change (e.g. cancel_cooking) instantly —
# refreshing right after sending a command can still read the pre-command
# status, making entities flip back and forth for a couple of seconds. A
# short settle delay before the follow-up refresh avoids that race.
COMMAND_SETTLE_DELAY = 1.5


class FryerCoordinator(DataUpdateCoordinator[FryerStatus]):
    """Poll the air fryer over LAN and expose its status to entities."""

    def __init__(self, hass: HomeAssistant, device: FryerMiot) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=f"{DOMAIN}_airfryer",
            update_interval=SCAN_INTERVAL,
        )
        self.device = device

    async def _async_update_data(self) -> FryerStatus:
        try:
            return await self.hass.async_add_executor_job(self.device.status)
        except (DeviceException, OSError) as err:
            raise UpdateFailed(f"Error communicating with the air fryer: {err}") from err

    async def async_call(self, func: Callable[..., Any], *args: Any) -> None:
        """Run a device write command, then refresh once it has settled."""
        await self.hass.async_add_executor_job(func, *args)
        await asyncio.sleep(COMMAND_SETTLE_DELAY)
        await self.async_request_refresh()

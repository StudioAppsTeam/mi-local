"""DataUpdateCoordinator for the air fryer device type.

The key feature this integration provides over the cloud-based
hass-xiaomi-miot is immediate "unavailable" detection when the device is
switched off at the wall: a poll that fails to reach the device over LAN
raises UpdateFailed, which HA turns into entity unavailability.
"""
from __future__ import annotations

import logging

from miio import DeviceException
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from ...const import DOMAIN
from .const import SCAN_INTERVAL
from .fryer import FryerMiot, FryerStatus

_LOGGER = logging.getLogger(__name__)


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

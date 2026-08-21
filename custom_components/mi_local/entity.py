"""Base entity shared by every device type in this integration."""
from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN


class MiLocalEntity(CoordinatorEntity):
    """Entity tied to a single Xiaomi device, of any supported device type.

    Availability is driven entirely by the coordinator: a failed poll marks
    every entity built on top of this base class as unavailable.
    """

    _attr_has_entity_name = True

    def __init__(
        self, coordinator, entry_id: str, model_name: str, device_name: str
    ) -> None:
        super().__init__(coordinator)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry_id)},
            manufacturer="Xiaomi",
            model=model_name,
            name=device_name,
        )

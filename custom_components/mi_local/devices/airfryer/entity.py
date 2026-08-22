"""Base entity for air fryer platforms."""
from __future__ import annotations

import time
from typing import Any

from ...entity import MiLocalEntity
from .const import SUPPORTED_MODELS
from .coordinator import FryerCoordinator

# How long an optimistic value is trusted over what the device reports before
# giving up on it (e.g. the command silently failed) and falling back to the
# real reading regardless.
OPTIMISTIC_TIMEOUT = 20


class FryerEntity(MiLocalEntity):
    """Entity tied to a single air fryer device."""

    def __init__(self, coordinator: FryerCoordinator, entry_id: str, model: str) -> None:
        super().__init__(
            coordinator, entry_id, SUPPORTED_MODELS.get(model, model), "Air Fryer"
        )
        self._optimistic_value: Any = None
        self._optimistic_since: float = 0.0

    def _set_optimistic(self, value: Any) -> None:
        """Show `value` immediately, ahead of the device confirming it."""
        self._optimistic_value = value
        self._optimistic_since = time.monotonic()
        self.async_write_ha_state()

    def _resolve_optimistic(self, real_value: Any) -> Any:
        """Return the optimistic value until the device confirms or times out.

        The device applies status changes with a lag, so a read taken right
        after a command can still report the old status. Trusting the value
        we just asked for — instead of every intermediate read — avoids the
        entity flip-flopping while the change settles.
        """
        if self._optimistic_value is None:
            return real_value
        if (
            real_value == self._optimistic_value
            or time.monotonic() - self._optimistic_since > OPTIMISTIC_TIMEOUT
        ):
            self._optimistic_value = None
            return real_value
        return self._optimistic_value

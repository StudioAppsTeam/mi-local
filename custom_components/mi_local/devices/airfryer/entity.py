"""Base entity for air fryer platforms."""
from __future__ import annotations

from ...entity import MiLocalEntity
from .const import SUPPORTED_MODELS
from .coordinator import FryerCoordinator


class FryerEntity(MiLocalEntity):
    """Entity tied to a single air fryer device."""

    def __init__(self, coordinator: FryerCoordinator, entry_id: str, model: str) -> None:
        super().__init__(
            coordinator, entry_id, SUPPORTED_MODELS.get(model, model), "Air Fryer"
        )

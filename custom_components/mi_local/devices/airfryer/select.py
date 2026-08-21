"""Select entities for the air fryer device type."""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.components.select import SelectEntity, SelectEntityDescription
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from ...const import DOMAIN
from .const import CONF_MODEL
from .coordinator import FryerCoordinator
from .entity import FryerEntity
from .fryer import FoodQuantity

FOOD_QUANTITY_OPTIONS: dict[str, FoodQuantity] = {
    "none": FoodQuantity.NONE,
    "single": FoodQuantity.SINGLE,
    "double": FoodQuantity.DOUBLE,
    "half": FoodQuantity.HALF,
    "full": FoodQuantity.FULL,
}
FOOD_QUANTITY_BY_VALUE = {value: option for option, value in FOOD_QUANTITY_OPTIONS.items()}

DESCRIPTION = SelectEntityDescription(
    key="food_quanty",
    translation_key="food_quanty",
    icon="mdi:food-drumstick-outline",
    options=list(FOOD_QUANTITY_OPTIONS),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up select entities from a config entry."""
    coordinator: FryerCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([FryerFoodQuantitySelect(coordinator, entry)])


class FryerFoodQuantitySelect(FryerEntity, SelectEntity):
    """Amount of food loaded into the fryer."""

    entity_description = DESCRIPTION

    def __init__(self, coordinator: FryerCoordinator, entry: ConfigEntry) -> None:
        super().__init__(coordinator, entry.entry_id, entry.data[CONF_MODEL])
        self._attr_unique_id = f"{entry.entry_id}_{DESCRIPTION.key}"

    @property
    def current_option(self) -> str | None:
        return FOOD_QUANTITY_BY_VALUE.get(self.coordinator.data.food_quanty)

    async def async_select_option(self, option: str) -> None:
        value = FOOD_QUANTITY_OPTIONS[option].value
        await self.hass.async_add_executor_job(
            self.coordinator.device.set_food_quanty, value
        )
        await self.coordinator.async_request_refresh()

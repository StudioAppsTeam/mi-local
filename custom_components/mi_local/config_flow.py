"""Config flow for the Mi Local integration.

Step 1 picks the device type. Step 2 onward is device-type specific — each
device type subpackage under devices/ contributes its own schema and
validation (see devices/airfryer/config_flow.py), and this class just wires
the step methods together.
"""
from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers.selector import (
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
)

from .const import CONF_DEVICE_TYPE, DEVICE_TYPE_AIRFRYER, DEVICE_TYPES, DOMAIN

STEP_USER_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_DEVICE_TYPE): SelectSelector(
            SelectSelectorConfig(
                options=DEVICE_TYPES,
                mode=SelectSelectorMode.DROPDOWN,
                translation_key="device_type",
            )
        )
    }
)


class MiLocalConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for the Mi Local integration."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Let the user pick which kind of device to add."""
        if user_input is not None:
            device_type = user_input[CONF_DEVICE_TYPE]
            if device_type == DEVICE_TYPE_AIRFRYER:
                return await self.async_step_airfryer()

        return self.async_show_form(step_id="user", data_schema=STEP_USER_SCHEMA)

    async def async_step_airfryer(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Configure an air fryer device (IP + token, model auto-detected)."""
        from .devices.airfryer.config_flow import (
            STEP_SCHEMA,
            async_validate,
            title_for,
            unique_id_for,
        )

        errors: dict[str, str] = {}

        if user_input is not None:
            entry_data, errors = await async_validate(self.hass, user_input)

            if entry_data is not None:
                entry_data[CONF_DEVICE_TYPE] = DEVICE_TYPE_AIRFRYER
                await self.async_set_unique_id(unique_id_for(entry_data))
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=title_for(entry_data), data=entry_data
                )

        return self.async_show_form(
            step_id="airfryer", data_schema=STEP_SCHEMA, errors=errors
        )

"""Config flow step for the air fryer device type.

Only local IP + token are asked for — no cloud login, which is a deliberate
choice: Xiaomi cloud login is flaky ("Could not login") and this integration
never needs the cloud for anything. The model is auto-detected via
device_info() when left blank.
"""
from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol
from miio import DeviceException

from homeassistant.const import CONF_HOST, CONF_TOKEN

from .const import CONF_MODEL, SUPPORTED_MODELS
from .fryer import FryerMiot

_LOGGER = logging.getLogger(__name__)

STEP_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_HOST): str,
        vol.Required(CONF_TOKEN): vol.All(str, vol.Length(min=32, max=32)),
        vol.Optional(CONF_MODEL): vol.In(SUPPORTED_MODELS),
    }
)


async def async_validate(
    hass, user_input: dict[str, Any]
) -> tuple[dict[str, Any] | None, dict[str, str]]:
    """Validate user input. Returns (entry_data, errors)."""
    errors: dict[str, str] = {}
    host = user_input[CONF_HOST]
    token = user_input[CONF_TOKEN]
    model = user_input.get(CONF_MODEL)

    device = FryerMiot(host, token)
    try:
        info = await hass.async_add_executor_job(device.info)
    except DeviceException:
        errors["base"] = "cannot_connect"
        return None, errors
    except Exception:  # noqa: BLE001
        _LOGGER.exception("Unexpected error validating the air fryer")
        errors["base"] = "unknown"
        return None, errors

    if model is None:
        model = info.model
    if model not in SUPPORTED_MODELS:
        errors["base"] = "unsupported_model"
        return None, errors

    return {CONF_HOST: host, CONF_TOKEN: token, CONF_MODEL: model}, errors


def title_for(entry_data: dict[str, Any]) -> str:
    """Return the config entry title for an air fryer."""
    return SUPPORTED_MODELS[entry_data[CONF_MODEL]]


def unique_id_for(entry_data: dict[str, Any]) -> str:
    """Return the unique id for an air fryer entry."""
    return entry_data[CONF_HOST]

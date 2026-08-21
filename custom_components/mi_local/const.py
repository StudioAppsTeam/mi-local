"""Constants for the Mi Local integration.

This is an umbrella integration: one domain, multiple Xiaomi device types.
Adding a new device type means adding a new key to DEVICE_TYPES plus a new
`devices/<type>/` subpackage — see devices/airfryer/ as the reference.
"""
from __future__ import annotations

DOMAIN = "mi_local"

CONF_DEVICE_TYPE = "device_type"

DEVICE_TYPE_AIRFRYER = "airfryer"

# Registry of supported device types. Display labels live in strings.json /
# translations/*.json under selector.device_type.options, not here — that's
# what makes the config flow dropdown follow the user's HA language.
DEVICE_TYPES: list[str] = [
    DEVICE_TYPE_AIRFRYER,
]

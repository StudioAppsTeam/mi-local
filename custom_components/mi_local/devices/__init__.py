"""Device type subpackages for the Mi Local integration.

Each subpackage here is a self-contained "mini integration" for one Xiaomi
device type: its own MIoT wrapper, coordinator, entity base, and platform
files (sensor.py, number.py, ...). The top-level platform dispatchers pick
the right subpackage based on the config entry's device type.
"""

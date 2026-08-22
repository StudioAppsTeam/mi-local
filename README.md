# Mi Local

Custom Home Assistant integration that controls Xiaomi devices exclusively
over LAN (local miio/MIoT protocol), with no dependency on Xiaomi's cloud for
day-to-day control.

It's a single "umbrella" integration: when you add it, you choose the
**device type** you want to control. Today only one is supported — the air
fryer — but it's designed to grow with more Xiaomi devices without adding a
new integration for each one.

## Supported devices

| Type | Status |
|---|---|
| Air fryer (`careli` group) | ✅ Supported |

## Why this integration?

- **Full control**: temperature, time, pause, resume, preheat and food
  quantity — not just on/off.
- **Immediate "unavailable" detection**: when the device is switched off at
  the wall, its entities become `unavailable` on the next poll cycle. Cloud-based
  integrations (like `hass-xiaomi-miot`) take much longer to notice this, or
  don't detect it reliably.
- **No cloud login**: the config flow only asks for a local IP + token. No
  dependency on Xiaomi credentials or servers.

## Supported air fryer models

Models sharing the same MIoT mapping (`careli` group):

| Model ID | Name |
|---|---|
| `careli.fryer.maf07` | Mi Smart Air Fryer Global |
| `careli.fryer.maf02` | Mi Smart Air Fryer Global (older) |
| `careli.fryer.maf05a` | Mi Smart Air Fryer EU |
| `careli.fryer.maf10a` | Mi Smart Air Fryer EU 6.5L |

Other Xiaomi air fryer models (`maf14`, `maf07d`, `maf15`, `viomi.fryer.v3`)
use a different MIoT layout and aren't supported yet.

## Entities (air fryer)

| Platform | Entity | Description |
|---|---|---|
| `sensor` | Status | Cooking status (standby, cooking, preheat...) |
| `sensor` | Time left | Minutes remaining in the current cook |
| `sensor` | Target temperature | Configured temperature, in °C |
| `sensor` | Device fault | Error code, if any |
| `sensor` | Scheduled time left | Minutes remaining on a delayed start set from another app (read-only) |
| `sensor` | Turn pot notice | Warns when the food needs flipping mid-cook |
| `number` | Target temperature | Editable, 40–200 °C |
| `number` | Target time | Editable, 1–1440 min |
| `switch` | Cook | Starts/cancels cooking |
| `switch` | Preheat | Enables/disables the preheat phase |
| `button` | Pause | Pauses the current cook |
| `button` | Resume | Resumes a paused cook |
| `select` | Food quantity | None / Single / Double / Half / Full |

## Lovelace cards

Ready-to-use dashboard cards for the air fryer (status card + full control
card with progress bar, +/- buttons and actions) are in
[`docs/lovelace-cards.md`](docs/lovelace-cards.md). They require
[`custom:button-card`](https://github.com/custom-cards/button-card) from HACS.

## Installation

### Via HACS (custom repository)

1. In HACS, add this repository as a custom "Integration" repository:
   `https://github.com/StudioAppsTeam/mi-local`.
2. Install "Mi Local" from HACS.
3. Restart Home Assistant.

### Manual

1. Copy the `custom_components/mi_local/` folder to
   `<config>/custom_components/` on your Home Assistant instance.
2. Restart Home Assistant.

## Configuration

1. Go to **Settings → Devices & Services → Add Integration** and search for
   "Mi Local".
2. Choose the **device type** (currently only "Air fryer").
3. Enter the device's **IP** on your local network.
4. Enter the local **token** (32 hex characters).
5. The **model** is auto-detected if left blank.

### Getting the token

The token can't be pulled directly from the Xiaomi Home app. Use the
[Xiaomi Cloud Token Extractor](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor)
pointed at the `de` (Europe) server to extract it from your Xiaomi account.

## Notes

- The default poll interval is 30 seconds.
- This integration never uses or needs a Xiaomi cloud login — control is
  100% local.

## License

MIT

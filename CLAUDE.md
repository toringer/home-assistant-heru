# HERU integration for Home Assistant

Custom integration (HACS) that controls Östberg HERU ventilation units over Modbus TCP.

## Commands

- Install dev and test dependencies: `scripts/setup`
- Tests, also run in CI: `python -m pytest` (the bare `pytest` command in the devcontainer is a separate install without Home Assistant)
- Formatting, checked in CI: `black .`
- Run Home Assistant on port 8123 with the integration loaded: `scripts/develop`

## Registers

- The register map is `assets/Modbus Registers IQC v1.4.pdf`. The unit sometimes accepts more than the map says (see the night cooling limits in `const.py`); don't "correct" such values back to the map.
- Addresses are written as in the map and are 1-based: `0x` coils, `1x` discrete inputs, `3x` input registers, `4x` holding registers. The coordinator subtracts 1 when talking to the unit.
- `HeruCoordinator` reads fixed blocks: 0x00001-7, 1x00001-54, 3x00001-34, 3x00041-46 and 4x00001-69. A register outside these returns `None` until the block is extended.
- Registers arrive unsigned. Convert values that can be negative (temperatures, recovery power) with `DATATYPE.INT16`, as in `sensor.py`.
- Temperature sensors have one decimal (scale 0.1), which requires firmware 1.09i or newer. Setpoints and limits are mostly whole degrees; check each register.

## Adding or changing an entity

1. Most entities are entries in the lists in `const.py`; calculated ones are classes in `sensor.py`.
2. Add it to the matching table in `README.md`.
3. Add a test in `tests/`. `tests/fake_modbus.py` simulates the unit, with registers keyed by the same addresses as `const.py`.

Entity names are set in `const.py`. Config flow and error texts are in `translations/`; keep `en.json` and `fr.json` in step.

Unique IDs are built from the host and register address. Changing the format makes users lose history unless the entity registry is migrated (see `async_migrate_unique_ids` in `config_flow.py`).

## Versions

- `hacs.json` has the oldest Home Assistant version that must keep working; `requirements_dev.txt` has the one used for development.
- `requirements_test.txt` pins the test package, which in turn pins Home Assistant. Bump it, and the version in the constraints URL there, together with `requirements_dev.txt`.
- Leave `VERSION` in `const.py` and `version` in `manifest.json` alone; the release workflow sets them.

## Safety

The integration controls a real ventilation unit. Never write to a live unit (Modbus, or Home Assistant actions on HERU entities) without explicit approval. Reading is fine.

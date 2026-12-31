"""Tests for the binary sensors."""

from homeassistant.helpers import entity_registry as er
import pytest

from custom_components.heru.const import DOMAIN

from .test_init import poll

ALARMS = {
    "1x00010": "fire_alarm",
    "1x00011": "rotor_alarm",
    "1x00021": "supply_fan_alarm",
    "1x00022": "exhaust_fan_alarm",
    "1x00025": "filter_timer_alarm",
    "1x00032": "cooling_alarm",
}
OTHERS = {
    "1x00002": "boost_input",
    "1x00003": "overpressure_input",
    "1x00028": "startup_1st_phase",
    "1x00029": "startup_2nd_phase",
    "1x00038": "night_cooling_active",
    "3x00034": "changeover_active",
}
BINARY_SENSORS = ALARMS | OTHERS


@pytest.mark.parametrize("address", BINARY_SENSORS)
async def test_binary_sensor(hass, client, setup_entry, freezer, address) -> None:
    """Each binary sensor follows its own register."""
    client.registers[address] = 1
    await poll(hass, freezer)
    for other, name in BINARY_SENSORS.items():
        state = hass.states.get(f"binary_sensor.heru_{name}")
        assert state.state == ("on" if other == address else "off")

    client.registers[address] = 0
    await poll(hass, freezer)
    state = hass.states.get(f"binary_sensor.heru_{BINARY_SENSORS[address]}")
    assert state.state == "off"


async def test_alarms_are_problems(hass, client, setup_entry) -> None:
    """Only the alarms are reported as problems."""
    for name in BINARY_SENSORS.values():
        state = hass.states.get(f"binary_sensor.heru_{name}")
        is_problem = state.attributes.get("device_class") == "problem"
        assert is_problem == (name in ALARMS.values())


async def test_old_sensors_are_removed(hass, client, config_entry) -> None:
    """Upgrading replaces the old sensors and leaves other sensors alone."""
    registry = er.async_get(hass)
    # Let the integration decide the unique ids, then recreate the old entities.
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    old = [
        registry.async_get_or_create(
            "sensor",
            DOMAIN,
            registry.async_get(f"binary_sensor.heru_{name}").unique_id,
            config_entry=config_entry,
        ).entity_id
        for name in BINARY_SENSORS.values()
    ]

    assert await hass.config_entries.async_reload(config_entry.entry_id)
    await hass.async_block_till_done()

    assert not any(registry.async_get(entity_id) for entity_id in old)
    assert registry.async_get("sensor.heru_outdoor_temperature")
    assert registry.async_get("binary_sensor.heru_fire_alarm")

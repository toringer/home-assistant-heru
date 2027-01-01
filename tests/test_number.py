"""Tests for the numbers."""

from homeassistant.util.unit_system import US_CUSTOMARY_SYSTEM
import pytest

from custom_components.heru.const import CONF_FAN_CONTROL

DIFF_LIMIT = "number.heru_night_cooling_indoor_outdoor_diff_limit"
MAX_LIMIT = "number.heru_setpoint_max_limit_comfort"
MIN_EXHAUST = "number.heru_min_exhaust_fan_speed"
MAX_EXHAUST = "number.heru_max_exhaust_fan_speed"


async def test_temperature_difference(hass, client, config_entry) -> None:
    """A difference is not converted as if it were a temperature."""
    hass.config.units = US_CUSTOMARY_SYSTEM
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    diff = hass.states.get(DIFF_LIMIT)
    assert diff.attributes["device_class"] == "temperature_delta"
    assert float(diff.state) == pytest.approx(3)
    assert diff.attributes["unit_of_measurement"] == "°C"

    limit = hass.states.get(MAX_LIMIT)
    assert limit.attributes["device_class"] == "temperature"
    assert float(limit.state) == pytest.approx(86)
    assert limit.attributes["unit_of_measurement"] == "°F"


@pytest.fixture
def fan_control_entry(hass, config_entry):
    """Return the config entry with fan control enabled."""
    hass.config_entries.async_update_entry(
        config_entry, data={**config_entry.data, CONF_FAN_CONTROL: True}
    )
    return config_entry


async def test_fan_speeds(hass, client, fan_control_entry) -> None:
    """The Min and Max exhaust fan speeds are percentages, not temperatures."""
    client.registers.update({"4x00005": 15, "4x00006": 70})
    assert await hass.config_entries.async_setup(fan_control_entry.entry_id)
    await hass.async_block_till_done()

    for entity_id, value in ((MIN_EXHAUST, 15), (MAX_EXHAUST, 70)):
        state = hass.states.get(entity_id)
        assert float(state.state) == value
        assert state.attributes["unit_of_measurement"] == "%"
        assert "device_class" not in state.attributes
        assert state.attributes["min"] == 10
        assert state.attributes["max"] == 100


async def test_fan_speed_write(hass, client, fan_control_entry) -> None:
    """Setting the Max exhaust fan speed writes the raw percentage."""
    assert await hass.config_entries.async_setup(fan_control_entry.entry_id)
    await hass.async_block_till_done()

    await hass.services.async_call(
        "number",
        "set_value",
        {"entity_id": MAX_EXHAUST, "value": 75},
        blocking=True,
    )
    assert client.writes == [("4x00006", 75)]


async def test_fan_speeds_need_fan_control(hass, client, setup_entry) -> None:
    """Without fan control the installer settings are not exposed."""
    assert hass.states.get(MIN_EXHAUST) is None
    assert hass.states.get(MAX_EXHAUST) is None
    assert hass.states.get(DIFF_LIMIT) is not None

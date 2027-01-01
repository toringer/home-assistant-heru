"""Tests for the numbers."""

from homeassistant.util.unit_system import US_CUSTOMARY_SYSTEM
import pytest

DIFF_LIMIT = "number.heru_night_cooling_indoor_outdoor_diff_limit"
MAX_LIMIT = "number.heru_setpoint_max_limit_comfort"
AWAY_EXHAUST = "number.heru_away_exhaust_fan_speed"
BOOST_EXHAUST = "number.heru_boost_exhaust_fan_speed"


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


async def test_fan_speeds(hass, client, config_entry) -> None:
    """The away and boost exhaust fan speeds are percentages, not temperatures."""
    client.registers.update({"4x00005": 15, "4x00006": 70})
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    for entity_id, value in ((AWAY_EXHAUST, 15), (BOOST_EXHAUST, 70)):
        state = hass.states.get(entity_id)
        assert float(state.state) == value
        assert state.attributes["unit_of_measurement"] == "%"
        assert "device_class" not in state.attributes
        assert state.attributes["min"] == 10
        assert state.attributes["max"] == 100

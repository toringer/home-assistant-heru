"""Tests for the numbers."""

from homeassistant.util.unit_system import US_CUSTOMARY_SYSTEM
import pytest

DIFF_LIMIT = "number.heru_night_cooling_indoor_outdoor_diff_limit"
MAX_LIMIT = "number.heru_setpoint_max_limit_comfort"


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

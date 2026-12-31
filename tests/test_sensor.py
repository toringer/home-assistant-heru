"""Tests for how raw register values become sensor states."""

import pytest


async def setup(hass, entry) -> None:
    """Set up the entry after the test has prepared the registers."""
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()


@pytest.mark.parametrize(
    ("raw", "expected"), [(215, 21.5), (0, 0), (-1, -0.1), (-123, -12.3)]
)
async def test_temperature(hass, client, config_entry, raw, expected) -> None:
    """Temperatures are signed and have one decimal."""
    client.set_signed("3x00002", raw)
    await setup(hass, config_entry)
    state = hass.states.get("sensor.heru_outdoor_temperature")
    assert float(state.state) == pytest.approx(expected)
    assert state.attributes["unit_of_measurement"] == "°C"


@pytest.mark.parametrize(
    ("raw", "power", "mode"),
    [(255, 100, "Heat"), (0, 0, "Off"), (-255, -100, "Cold")],
)
async def test_recovery(hass, client, config_entry, raw, power, mode) -> None:
    """The sign of the recovery power gives the recovery mode."""
    client.set_signed("3x00030", raw)
    await setup(hass, config_entry)
    state = hass.states.get("sensor.heru_current_heat_cold_recovery_power")
    assert float(state.state) == pytest.approx(power)
    assert hass.states.get("sensor.heru_recovery_mode").state == mode


async def test_recycle_efficiency(hass, client, setup_entry) -> None:
    """(17 - 5) / (21 - 5) is 75 %."""
    state = hass.states.get("sensor.heru_recycle_efficiency")
    assert float(state.state) == pytest.approx(75)


async def test_enum(hass, client, config_entry) -> None:
    """Enum registers map to options."""
    client.registers.update({"3x00023": 2, "4x00012": 1})
    await setup(hass, config_entry)
    assert hass.states.get("sensor.heru_current_supply_fan_step").state == "Standard"
    assert hass.states.get("sensor.heru_temperature_regulation_mode").state == "Extract"


async def test_quality_sensor(hass, client, config_entry) -> None:
    """The type register decides the unit; missing sensors are disabled."""
    client.registers.update({"3x00041": 2, "3x00042": 640})
    await setup(hass, config_entry)
    state = hass.states.get("sensor.heru_quality_sensor_1")
    assert float(state.state) == 640
    assert state.attributes["unit_of_measurement"] == "ppm"
    assert hass.states.get("sensor.heru_quality_sensor_2") is None


@pytest.mark.parametrize(
    ("name", "address", "raw", "expected", "unit", "device_class"),
    [
        ("current_supply_fan_power", "3x00025", 60, 60, "%", None),
        ("current_exhaust_fan_power", "3x00026", 60, 60, "%", None),
        ("current_supply_fan_speed", "3x00027", 1500, 1500, "rpm", None),
        ("current_exhaust_fan_speed", "3x00028", 1500, 1500, "rpm", None),
        ("current_cooling_power", "3x00031", 255, 100, "%", None),
        ("current_supply_fan_control_voltage", "3x00032", 65, 6.5, "V", "voltage"),
        ("current_exhaust_fan_control_voltage", "3x00033", 65, 6.5, "V", "voltage"),
    ],
)
async def test_measurements(
    hass, client, config_entry, name, address, raw, expected, unit, device_class
) -> None:
    """Measurements get long-term statistics and the right device class."""
    client.registers[address] = raw
    await setup(hass, config_entry)
    state = hass.states.get(f"sensor.heru_{name}")
    assert float(state.state) == pytest.approx(expected)
    assert state.attributes["unit_of_measurement"] == unit
    assert state.attributes["state_class"] == "measurement"
    assert state.attributes.get("device_class") == device_class


async def test_filter_days_left(hass, client, config_entry) -> None:
    """The filter timer is a duration in days."""
    client.registers["3x00020"] = 120
    await setup(hass, config_entry)
    state = hass.states.get("sensor.heru_filter_days_left")
    assert float(state.state) == 120
    assert state.attributes["unit_of_measurement"] == "d"
    assert state.attributes["device_class"] == "duration"

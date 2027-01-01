"""Tests for setup, polling and writes through the coordinator."""

from datetime import timedelta

from homeassistant.config_entries import ConfigEntryState
from homeassistant.const import STATE_UNAVAILABLE
from homeassistant.exceptions import HomeAssistantError
from homeassistant.util import dt as dt_util
import pytest
from pytest_homeassistant.common import async_fire_time_changed

from custom_components.heru.const import DEFAULT_SCAN_INTERVAL

OUTDOOR = "sensor.heru_outdoor_temperature"


async def poll(hass, freezer) -> None:
    """Move time forward to the next poll."""
    freezer.tick(timedelta(seconds=DEFAULT_SCAN_INTERVAL + 1))
    async_fire_time_changed(hass, dt_util.utcnow())
    await hass.async_block_till_done(wait_background_tasks=True)


async def test_setup_and_unload(hass, client, setup_entry) -> None:
    """The entry loads, and closes the connection when unloaded."""
    assert setup_entry.state is ConfigEntryState.LOADED
    assert client.connected

    assert await hass.config_entries.async_unload(setup_entry.entry_id)
    assert setup_entry.state is ConfigEntryState.NOT_LOADED
    assert not client.connected


async def test_setup_retries_when_unreachable(hass, client, config_entry) -> None:
    """An unreachable unit makes Home Assistant retry later."""
    client.reachable = False
    await hass.config_entries.async_setup(config_entry.entry_id)
    assert config_entry.state is ConfigEntryState.SETUP_RETRY


async def test_poll_updates_and_recovers(hass, client, setup_entry, freezer) -> None:
    """Polling picks up new values, and entities survive a lost connection."""
    client.registers["3x00002"] = 61
    await poll(hass, freezer)
    assert float(hass.states.get(OUTDOOR).state) == pytest.approx(6.1)

    client.reachable = client.connected = False
    await poll(hass, freezer)
    assert hass.states.get(OUTDOOR).state == STATE_UNAVAILABLE

    client.reachable = True
    await poll(hass, freezer)
    assert float(hass.states.get(OUTDOOR).state) == pytest.approx(6.1)


@pytest.mark.parametrize(
    ("domain", "service", "data", "expected"),
    [
        (
            "switch",
            "turn_on",
            {"entity_id": "switch.heru_boost_mode"},
            ("0x00003", True),
        ),
        (
            "switch",
            "turn_on",
            {"entity_id": "switch.heru_heater_enabled"},
            ("4x00067", 1),
        ),
        (
            "button",
            "press",
            {"entity_id": "button.heru_clear_alarms"},
            ("0x00005", True),
        ),
        (
            "climate",
            "set_temperature",
            {"entity_id": "climate.heru_comfort", "temperature": 22},
            ("4x00002", 22),
        ),
        (
            "number",
            "set_value",
            {
                "entity_id": "number.heru_night_cooling_indoor_outdoor_diff_limit",
                "value": 7,
            },
            ("4x00020", 70),
        ),
        (
            "number",
            "set_value",
            {"entity_id": "number.heru_boost_exhaust_fan_speed", "value": 75},
            ("4x00006", 75),
        ),
    ],
)
async def test_writes(
    hass, client, setup_entry, domain, service, data, expected
) -> None:
    """Actions write the expected raw value to the expected register."""
    await hass.services.async_call(domain, service, data, blocking=True)
    assert client.writes == [expected]


async def test_rejected_write_raises(hass, client, setup_entry) -> None:
    """A write the unit rejects is reported to the user."""
    client.reject_writes = True
    with pytest.raises(HomeAssistantError) as exc_info:
        await hass.services.async_call(
            "switch",
            "turn_on",
            {"entity_id": "switch.heru_boost_mode"},
            blocking=True,
        )
    assert exc_info.value.translation_key == "write_failed"
    assert hass.states.get("switch.heru_boost_mode").state == "off"

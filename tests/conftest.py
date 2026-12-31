"""Fixtures for the HERU tests."""

from collections.abc import Generator
from unittest.mock import patch

from homeassistant.core import HomeAssistant
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.heru.const import (
    CONF_DEVICE_NAME,
    CONF_FAN_CONTROL,
    CONF_HOST_NAME,
    CONF_HOST_PORT,
    DOMAIN,
)

from .fake_modbus import FakeModbusClient


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Let Home Assistant load the integration from custom_components."""


@pytest.fixture
def client() -> Generator[FakeModbusClient]:
    """Replace the Modbus client everywhere the integration creates one."""
    fake = FakeModbusClient()
    fake.registers.update(
        {
            "0x00001": True,  # Power
            "3x00002": 50,  # Outdoor 5.0 °C
            "3x00003": 185,  # Supply 18.5 °C
            "3x00004": 210,  # Extract 21.0 °C
            "3x00007": 170,  # Heat recovery 17.0 °C
            "4x00002": 20,  # Setpoint
            "4x00020": 30,  # Night cooling diff. limit 3.0 °C
            "4x00048": 30,  # Setpoint max limit
        }
    )
    with (
        patch("custom_components.heru.AsyncModbusTcpClient", return_value=fake),
        patch(
            "custom_components.heru.helpers.config_flow.AsyncModbusTcpClient",
            return_value=fake,
        ),
    ):
        yield fake


@pytest.fixture
def config_entry(hass: HomeAssistant) -> MockConfigEntry:
    """Return a config entry that is added but not set up."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="HERU",
        data={
            CONF_DEVICE_NAME: "HERU",
            CONF_HOST_NAME: "192.0.2.10",
            CONF_HOST_PORT: 502,
            CONF_FAN_CONTROL: False,
        },
    )
    entry.add_to_hass(hass)
    return entry


@pytest.fixture
async def setup_entry(
    hass: HomeAssistant, client: FakeModbusClient, config_entry: MockConfigEntry
) -> MockConfigEntry:
    """Set up the integration against the fake unit."""
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    return config_entry

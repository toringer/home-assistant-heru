"""Tests for the config and options flows."""

from homeassistant.config_entries import SOURCE_USER
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import entity_registry as er

from custom_components.heru.const import (
    CONF_DEVICE_NAME,
    CONF_FAN_CONTROL,
    CONF_HOST_NAME,
    CONF_HOST_PORT,
    CONF_SCAN_INTERVAL,
    DOMAIN,
)

USER_INPUT = {
    CONF_DEVICE_NAME: "HERU",
    CONF_HOST_NAME: "192.0.2.10",
    CONF_HOST_PORT: 502,
    CONF_FAN_CONTROL: False,
}


async def test_user_flow(hass, client) -> None:
    """A failed connection shows an error, and the user can try again."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {}

    client.reachable = False
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], USER_INPUT
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": "failed_to_connect"}

    client.reachable = True
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], USER_INPUT
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "HERU"
    assert result["data"] == USER_INPUT


async def test_options_flow_moves_entities(hass, client, setup_entry) -> None:
    """Changing the host keeps the entities instead of creating new ones."""
    registry = er.async_get(hass)
    entity_id = "sensor.heru_outdoor_temperature"
    count = len(er.async_entries_for_config_entry(registry, setup_entry.entry_id))
    assert registry.async_get(entity_id).unique_id == "1920210_3x00002"

    result = await hass.config_entries.options.async_init(setup_entry.entry_id)
    assert result["type"] is FlowResultType.FORM
    options = {
        CONF_HOST_NAME: "192.0.2.20",
        CONF_HOST_PORT: 502,
        CONF_SCAN_INTERVAL: 60,
    }
    result = await hass.config_entries.options.async_configure(
        result["flow_id"], options
    )
    await hass.async_block_till_done()

    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert setup_entry.options == options
    assert registry.async_get(entity_id).unique_id == "1920220_3x00002"
    entries = er.async_entries_for_config_entry(registry, setup_entry.entry_id)
    assert len(entries) == count
    assert float(hass.states.get(entity_id).state) == 5

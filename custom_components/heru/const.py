"""Constants file"""

from homeassistant.const import EntityCategory, Platform
from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass
from homeassistant.components.binary_sensor import BinarySensorDeviceClass
from homeassistant.components.number import NumberDeviceClass

NAME = "HERU"
DOMAIN = "heru"
DOMAIN_DATA = f"{DOMAIN}_data"
VERSION = "0.1.0"
MANUFACTURER = "Östberg"

# Icon
ICON_FAN = "mdi:fan"
ICON_HEAT_WAVE = "mdi:heat-wave"
ICON_EXCHANGE = "mdi:swap-horizontal"
ICON_ALARM = "mdi:bell"
ICON_SWITCH = "mdi:electric-switch"
ICON_THERMOMETER = "mdi:thermometer"
ICON_SWITCH = "mdi:toggle-switch-variant"
ICON_PLAY = "mdi:play-circle-outline"
ICON_TIME_SYNC = "mdi:timer-sync"
ICON_CALENDAR = "mdi:calendar"
ICON_THERMOSTAT = "mdi:home-thermometer"
ICON_START = "mdi:ray-start-arrow"
ICON_COOLING = "mdi:snowflake"
ICON_THERMOMETER_LINES = "mdi:thermometer-lines"
ICON_AIR_PURIFIER = "mdi:air-purifier"

# Platforms
SENSOR = Platform.SENSOR
SWITCH = Platform.SWITCH
BUTTON = Platform.BUTTON
NUMBER = Platform.NUMBER
SELECT = Platform.SELECT
CLIMATE = Platform.CLIMATE
BINARY_SENSOR = Platform.BINARY_SENSOR
FAN = Platform.FAN
PLATFORMS = [SENSOR, SWITCH, BUTTON, CLIMATE, NUMBER, BINARY_SENSOR, FAN]
# PLATFORMS = [SWITCH, SENSOR, BUTTON, NUMBER, SELECT]

# Modbus
DEFAULT_SLAVE = 1
REGISTER_HOLDING = "holding"
REGISTER_COILS = "coils"

# Configuration and options
CONF_HOST_NAME = "host_name"
CONF_HOST_PORT = "host_port"
CONF_DEVICE_NAME = "device_name"
CONF_FAN_CONTROL = "fan_control"
CONF_SCAN_INTERVAL = "scan_interval"
DEFAULT_SCAN_INTERVAL = 15  # seconds
MIN_SCAN_INTERVAL = 5
MAX_SCAN_INTERVAL = 3600

# Modbus register types
INPUT_REGISTERS = "input_registers"
INPUT_REGISTERS_BINARY = "input_registers_binary"
DISCRETE_INPUTS = "discrete_inputs"
HOLDING_REGISTERS = "holding_registers"
COIL = "coil"

#  Button class types
BUTTON_CLASS_START = "button_class_start"
BUTTON_CLASS_SET_TIME = "button_class_set_time"


HERU_SENSORS = [
    {
        "name": "Outdoor temperature",
        "modbus_address": "3x00002",
        "scale": 0.1,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Supply air temperature",
        "modbus_address": "3x00003",
        "scale": 0.1,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Extract air temperature",
        "modbus_address": "3x00004",
        "scale": 0.1,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Exhaust air temperature",
        "modbus_address": "3x00005",
        "scale": 0.1,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Heat recovery temperature",
        "modbus_address": "3x00007",
        "scale": 0.1,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Room temperature",
        "modbus_address": "3x00008",
        "scale": 0.1,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
        "entity_registry_enabled_default": False,
    },
    {
        "name": "Current exhaust fan power",
        "modbus_address": "3x00026",
        "scale": 1,
        "icon": ICON_FAN,
        "unit_of_measurement": "%",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current exhaust fan speed",
        "modbus_address": "3x00028",
        "scale": 1,
        "icon": ICON_FAN,
        "unit_of_measurement": "rpm",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current exhaust fan control voltage",
        "modbus_address": "3x00033",
        "scale": 0.1,
        "icon": ICON_FAN,
        "unit_of_measurement": "V",
        "device_class": SensorDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current heating power",
        "modbus_address": "3x00029",
        "scale": 0.3921568627,
        "precision": 2,
        "icon": ICON_HEAT_WAVE,
        "unit_of_measurement": "%",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current cooling power",
        "modbus_address": "3x00031",
        "scale": 0.3921568627,
        "precision": 2,
        "icon": ICON_HEAT_WAVE,
        "unit_of_measurement": "%",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current supply fan power",
        "modbus_address": "3x00025",
        "scale": 1,
        "icon": ICON_FAN,
        "unit_of_measurement": "%",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current supply fan speed",
        "modbus_address": "3x00027",
        "scale": 1,
        "icon": ICON_FAN,
        "unit_of_measurement": "rpm",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current supply fan control voltage",
        "modbus_address": "3x00032",
        "scale": 0.1,
        "icon": ICON_FAN,
        "unit_of_measurement": "V",
        "device_class": SensorDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current heat/cold recovery power",
        "modbus_address": "3x00030",
        "scale": 0.3921568627,
        "precision": 2,
        "icon": ICON_EXCHANGE,
        "unit_of_measurement": "%",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Current supply fan step",
        "modbus_address": "3x00023",
        "scale": None,
        "icon": ICON_FAN,
        "unit_of_measurement": None,
        "device_class": SensorDeviceClass.ENUM,
        "state_class": None,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
        "options": ["Off", "Minimum", "Standard", "Maximum"],
    },
    {
        "name": "Current exhaust fan step",
        "modbus_address": "3x00024",
        "scale": None,
        "icon": ICON_FAN,
        "unit_of_measurement": None,
        "device_class": SensorDeviceClass.ENUM,
        "state_class": None,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
        "options": ["Off", "Minimum", "Standard", "Maximum"],
    },
    {
        "name": "Filter days left",
        "modbus_address": "3x00020",
        "scale": 1,
        "icon": ICON_CALENDAR,
        "unit_of_measurement": "d",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": None,
        "entity_category": None,
        "register_type": INPUT_REGISTERS,
    },
    {
        "name": "Temperature regulation mode",
        "modbus_address": "4x00012",
        "scale": None,
        "icon": ICON_THERMOMETER_LINES,
        "unit_of_measurement": None,
        "device_class": SensorDeviceClass.ENUM,
        "state_class": None,
        "entity_category": None,
        "register_type": HOLDING_REGISTERS,
        "options": ["Supply", "Extract", "Room", "Extract S/W", "Room S/W"],
    },
]


HERU_BINARY_SENSORS = [
    {
        "name": "Boost input",
        "modbus_address": "1x00002",
        "icon": ICON_SWITCH,
        "device_class": None,
        "entity_category": None,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Changeover active",
        "modbus_address": "3x00034",
        "icon": ICON_CALENDAR,
        "device_class": None,
        "entity_category": None,
        "register_type": INPUT_REGISTERS_BINARY,
    },
    {
        "name": "Cooling alarm",
        "modbus_address": "1x00032",
        "icon": ICON_ALARM,
        "device_class": BinarySensorDeviceClass.PROBLEM,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Exhaust fan alarm",
        "modbus_address": "1x00022",
        "icon": ICON_ALARM,
        "device_class": BinarySensorDeviceClass.PROBLEM,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Filter timer alarm",
        "modbus_address": "1x00025",
        "icon": ICON_ALARM,
        "device_class": BinarySensorDeviceClass.PROBLEM,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Fire alarm",
        "modbus_address": "1x00010",
        "icon": ICON_ALARM,
        "device_class": BinarySensorDeviceClass.PROBLEM,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Night cooling active",
        "modbus_address": "1x00038",
        "icon": ICON_COOLING,
        "device_class": None,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Overpressure input",
        "modbus_address": "1x00003",
        "icon": ICON_SWITCH,
        "device_class": None,
        "entity_category": None,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Rotor alarm",
        "modbus_address": "1x00011",
        "icon": ICON_ALARM,
        "device_class": BinarySensorDeviceClass.PROBLEM,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Startup 1st phase",
        "modbus_address": "1x00028",
        "icon": ICON_START,
        "device_class": None,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Startup 2nd phase",
        "modbus_address": "1x00029",
        "icon": ICON_START,
        "device_class": None,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
    {
        "name": "Supply fan alarm",
        "modbus_address": "1x00021",
        "icon": ICON_ALARM,
        "device_class": BinarySensorDeviceClass.PROBLEM,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "register_type": DISCRETE_INPUTS,
    },
]


HERU_NUMBERS = [
    {
        "name": "Night cooling indoor-outdoor diff. limit",
        "modbus_address": "4x00020",
        "scale": 0.1,
        "min_value": 1,
        "max_value": 10,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": NumberDeviceClass.TEMPERATURE_DELTA,
    },
    {
        "name": "Night cooling exhaust high limit",
        "modbus_address": "4x00021",
        "scale": 1,
        # The IQC register map says 18-24, but the unit accepts 15-40.
        "min_value": 15,
        "max_value": 40,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": NumberDeviceClass.TEMPERATURE,
    },
    {
        "name": "Night cooling exhaust low limit",
        "modbus_address": "4x00022",
        "scale": 1,
        # The IQC register map says 19-26, but the unit accepts 15-35.
        "min_value": 15,
        "max_value": 35,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": NumberDeviceClass.TEMPERATURE,
    },
    {
        "name": "Setpoint max limit (Comfort)",
        "modbus_address": "4x00048",
        "scale": 1,
        "min_value": 15,
        "max_value": 40,
        "icon": ICON_THERMOMETER,
        "unit_of_measurement": "°C",
        "device_class": NumberDeviceClass.TEMPERATURE,
    },
]


# Numbers that are only created when fan control is enabled. They are set in the
# installer menu of the remote (Service -> Installation -> Fan regulation).
HERU_FAN_CONTROL_NUMBERS = [
    {
        "name": "Min exhaust fan speed",
        "modbus_address": "4x00005",
        "scale": 1,
        # "Min exhaust fan speed, EC" in the register map. Away mode and
        # schedule programs with fan speed Min use it. The unit sets the supply
        # fan from the ratio of the standard fan speeds. The map allows 0-100;
        # 0 would stop the exhaust fan.
        "min_value": 10,
        "max_value": 100,
        "icon": ICON_FAN,
        "unit_of_measurement": "%",
        "device_class": None,
    },
    {
        "name": "Max exhaust fan speed",
        "modbus_address": "4x00006",
        "scale": 1,
        # "Max exhaust fan speed, EC" in the register map. Boost mode and
        # schedule programs with fan speed Max use it. The unit sets the supply
        # fan from the ratio of the standard fan speeds.
        "min_value": 10,
        "max_value": 100,
        "icon": ICON_FAN,
        "unit_of_measurement": "%",
        "device_class": None,
    },
]


HERU_BUTTONS = [
    {
        "name": "Clear Alarms",
        "modbus_address": "0x00005",
        "icon": ICON_PLAY,
        "entity_class": BUTTON_CLASS_START,
    },
    {
        "name": "Reset filter timer",
        "modbus_address": "0x00006",
        "icon": ICON_PLAY,
        "entity_class": BUTTON_CLASS_START,
    },
    {
        "name": "Sync date and time",
        "modbus_address": "4x00400",
        "icon": ICON_TIME_SYNC,
        "entity_class": BUTTON_CLASS_SET_TIME,
    },
]


HERU_SWITCHES = [
    {
        "name": "Power",
        "modbus_address": "0x00001",
        "icon": ICON_SWITCH,
        "register_type": COIL,
    },
    {
        "name": "Overpressure mode",
        "modbus_address": "0x00002",
        "icon": ICON_SWITCH,
        "register_type": COIL,
    },
    {
        "name": "Boost mode",
        "modbus_address": "0x00003",
        "icon": ICON_SWITCH,
        "register_type": COIL,
    },
    {
        "name": "Away mode",
        "modbus_address": "0x00004",
        "icon": ICON_SWITCH,
        "register_type": COIL,
    },
    {
        "name": "Preheater enabled",
        "modbus_address": "4x00064",
        "icon": ICON_SWITCH,
        "register_type": HOLDING_REGISTERS,
    },
    {
        "name": "Heater enabled",
        "modbus_address": "4x00067",
        "icon": ICON_SWITCH,
        "register_type": HOLDING_REGISTERS,
    },
    {
        "name": "Night cooling enabled",
        "modbus_address": "4x00019",
        "icon": ICON_COOLING,
        "register_type": HOLDING_REGISTERS,
    },
    {
        "name": "Cooler enabled",
        "modbus_address": "4x00069",
        "icon": ICON_COOLING,
        "register_type": HOLDING_REGISTERS,
    },
]


HERU_CLIMATES = [
    {
        "name": "Comfort",
        "modbus_address": "4x00002",
        "icon": ICON_THERMOSTAT,
    }
]

HERU_FANS = [
    {
        "name": "Supply fan",
        "modbus_address": "4x00003",
        "modbus_address_get": "3x00025",
        "icon": ICON_FAN,
    },
    {
        "name": "Exhaust fan",
        "modbus_address": "4x00004",
        "modbus_address_get": "3x00026",
        "icon": ICON_FAN,
    },
]

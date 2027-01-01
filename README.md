[![GitHub Release][releases-shield]][releases]
[![Total downloads][total-downloads-shield]][total-downloads]
[![Latest release downloads][latest-release-downloads-shield]][latest-release-downloads]

<p align="right">
<img width="250" alt="Logo" src="https://raw.githubusercontent.com/toringer/home-assistant-heru/master/assets/logo.png">
</p>

# HERU energy recovery unit component for Home Assistant


Control and monitor your Östberg HERU energy recovery unit from Home Assistant through the onboard modbus interface.

<p align="center">
<img width="250" alt="Sensors" src="https://raw.githubusercontent.com/toringer/home-assistant-heru/master/assets/sensors.png"><img width="250" alt="Controls" src="https://raw.githubusercontent.com/toringer/home-assistant-heru/master/assets/controls.png"><img width="250" alt="Diagnostic" src="https://raw.githubusercontent.com/toringer/home-assistant-heru/master/assets/diagnostic.png">
</p>


*__Note__: The integration requires HERU firmware version 1.09i or newer. Version 1.09i introduced one decimal to temperature sensors, and therefore needs to be scaled. The integration has been verified with HERU firmware version 1.18

### Sensors
| Sensor  | Modbus register |
| ------------- | ------------- |
|Current cooling power|3x00031|
|Current exhaust fan control voltage|3x00033|
|Current exhaust fan power|3x00026|
|Current exhaust fan speed|3x00028|
|Current exhaust fan step|3x00024|
|Current heating power|3x00029|
|Current heat/cold recovery power[^2]|3x00030|
|Current supply fan control voltage|3x00032|
|Current supply fan power|3x00025|
|Current supply fan speed|3x00027|
|Current supply fan step|3x00023|
|Exhaust air temperature|3x00005|
|Extract air temperature|3x00004|
|Filter days left|3x00020|
|Heat recovery temperature|3x00007|
|Last seen|_Calculated_|
|Outdoor temperature | 3x00002  |
|Quality sensor 1[^1]|3x00042|
|Quality sensor 2[^1]|3x00044|
|Quality sensor 3[^1]|3x00046|
|Recovery mode (Off, Heat, Cold)[^2]|_Calculated_ (3x00030)|
|Recycle efficiency|_Calculated_|
|Room temperature (default disabled)|3x00008|
|Supply air temperature|3x00003|
|Temperature regulation mode|4x00012|

[^1]: When a physical quality sensors is installed in the HERU, the Home Assistant component must be reloaded to allow the sensors unit of measurements to be reset.

[^2]: Since HERU firmware 1.10, the recovery power is in the range -100 to 100 %: positive during heat recovery and negative during cold recovery (the IQC display shows a blue fan symbol). *Recovery mode* shows the direction.

[^3]: Only created when the `Enable Fan Control` option is enabled, see [Fan Control](#fan-control).

### Binary sensors
| Binary sensor  | Modbus register |
| ------------- | ------------- |
|Boost input|1x00002|
|Changeover active|3x00034|
|Cooling alarm|1x00032|
|Exhaust fan alarm|1x00022|
|Filter timer alarm|1x00025|
|Fire alarm|1x00010|
|Night cooling active|1x00038|
|Overpressure input|1x00003|
|Rotor alarm|1x00011|
|Startup 1st phase|1x00028|
|Startup 2nd phase|1x00029|
|Supply fan alarm|1x00021|

These were previously regular sensors. Automations, dashboards and templates that use for example `sensor.heru_fire_alarm` must be changed to `binary_sensor.heru_fire_alarm`. The states are still `on` and `off`. The old sensors are removed automatically, and their history is not carried over.

### Buttons
| Button  | Modbus register |
| ------------- | ------------- |
| Clear Alarms |0x00005|
|Reset filter timer|0x00006|
|Sync date and time|4x00400 - 4x00405|


### Switches
| Switch  | Modbus register |
| ------------- | ------------- |
|Away mode|0x00004|
|Boost mode|0x00003|
|Cooler enabled|4x00069|
|Heater enabled|4x00067|
|Night cooling enabled|4x00019|
|Overpressure mode|0x00002|
|Power|0x00001|
|Preheater enabled|4x00064|

### Fans
| Fan  | Modbus register |
| ------------- | ------------- |
|Exhaust fan[^3]|4x00004 (set), 3x00026 (actual)|
|Supply fan[^3]|4x00003 (set), 3x00025 (actual)|

### Numbers
| Number  | Modbus register |
| ------------- | ------------- |
|Max exhaust fan speed[^3]|4x00006|
|Min exhaust fan speed[^3]|4x00005|
|Night cooling exhaust high limit|4x00021|
|Night cooling exhaust low limit|4x00022|
|Night cooling indoor-outdoor diff. limit|4x00020|
|Setpoint max limit (Comfort)|4x00048|

## Installation

### HACS
1. In Home Assistant go to HACS -> Integrations. Click on "+ Explore & Download Repositories" and search for "HERU".

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=toringer&repository=home-assistant-heru&category=integration)

2. In Home Assistant go to Settings -> Devices & Services -> Integrations. Click on "+ Add integration" and search for "HERU".

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=heru)


## Configuration HERU unit

Enable modbus and network on the HERU unit in the service menu using `1991` as pin code.

## Poll interval

By default the unit is read every 15 seconds. To change this, go to the HERU entry
under Settings -> Devices & Services and click **Configure**. Allowed values are 5 to 3600 seconds.
A longer interval means less Modbus traffic and fewer state changes in the recorder,
but slower updates.

## Fan Control

When adding a HERU integration entry the `Enable Fan Control` option can be enabled
to allow control of the supply and exhaust fans using two `fan` entities. Note
that the `fan` entities are only available when the `Enable Fan Control` option
is enabled during the creation of the entry.

> [!CAUTION]
> **For qualified technicians only!** The HERU remote control shows this warning when
> you open the *Installation* menu, where the fan speeds are set. The same applies here:
> only enable fan control if you understand the consequences. The HERU unit has a built-in control
> system that manages the fan speeds based on the configured setpoints and environmental
> conditions. Directly controlling the fans can lead to suboptimal performance or
> even damage to the unit or your home if not done correctly!

> [!TIP]
> To add the fan control to an existing HERU integration entry, you can remove the
> integration and re-add it **using the same name** with the `Enable Fan Control`
> option enabled.

### Fan Control Quirks

There are some quirks when using the fan control that are important to understand:

1. Setting the fan speed always changes the **standard** fan speed in the HERU unit,
   even if the HERU unit is in a different mode (e.g., boost, away, night cooling).

2. The fan speed shown is the *actual* fan speed, which is not the same as the standard
   fan speed if the HERU unit is in a different mode (e.g., boost, away, night cooling).  
   But changing the standard fan speed will also affect the *supply* fan speed for
   the different modes (boost, away) since the HERU unit uses the ratio between the
   standard exhaust and supply fan speeds to determine the supply fan speed in the
   other modes.

If using the fan control it is recommended to not use the HERU unit's built-in
modes (boost, away, night cooling) and instead use Home Assistant automations to
fully control the fan speeds.

### Min and Max fan speeds

With fan control enabled the entry also gets the numbers `Min exhaust fan speed`
and `Max exhaust fan speed`. These are the Min and Max fan steps from the installer
menu of the remote (`Service` -> `Installation` -> `Fan regulation`). Away mode uses
the Min step, boost mode the Max step, and a schedule program can use either.
Only the exhaust value can be set: the unit derives the supply fan speed of each
step from the ratio between the standard supply and exhaust fan speeds.

[releases-shield]: https://img.shields.io/github/v/release/toringer/home-assistant-heru?style=flat-square
[releases]: https://github.com/toringer/home-assistant-heru/releases
[total-downloads-shield]: https://img.shields.io/github/downloads/toringer/home-assistant-heru/total?style=flat-square
[total-downloads]: https://github.com/toringer/home-assistant-heru
[latest-release-downloads-shield]: https://img.shields.io/github/downloads/toringer/home-assistant-heru/latest/total?style=flat-square
[latest-release-downloads]: https://github.com/toringer/home-assistant-heru

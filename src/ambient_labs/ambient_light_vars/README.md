# Ambient Light Vars Brick

This Brick reads an ambient light sensor periodically and reports the illuminance in lux with a dark/bright state. It is a third-party brick with variables and no container: threshold, period and label are set in **Brick Configuration**. Without a real sensor it produces a simulated, slowly drifting reading.

## Overview

The Ambient Light Vars Brick allows you to:

- Take illuminance readings at a fixed interval in the background.
- Receive every reading through a callback.
- Classify the environment as dark or bright against a configurable threshold.

## Prerequisites

- **Supported boards**: Arduino® UNO™ Q and Arduino VENTUNO™ Q.
- **Sensor**: optional. Any function returning lux can act as the sensor.

## Code example and usage

```python
from arduino.app_utils import App
from ambient_labs.ambient_light_vars import AmbientLightVars

def on_reading(reading):
    print(f"{reading['lux']} lux -> {reading['state']}")

light = AmbientLightVars(on_reading=on_reading)

App.run()
```

## Configuration

Set these variables in **Brick Configuration** in App Lab:

| Variable | Description | Default |
|----------|-------------|---------|
| `LIGHT_THRESHOLD_LUX` | Illuminance below which the environment is reported as dark | `100` |
| `LIGHT_PERIOD_SEC` | Seconds between two readings | `2` |
| `LIGHT_LABEL` | Label printed in front of every reading in the logs | `room` |

The constructor arguments win over the variables: `AmbientLightVars(threshold=50, period_sec=5, label="desk")`.

## Methods

- **`read_once()`**: Takes a single reading and returns a dictionary with `lux`, `state` and `threshold`.
- **`last_reading()`**: Returns the most recent reading, or `None` before the first one.

## Errors

- The constructor raises `ValueError` if the threshold is negative or the period is not positive, also when they come from the variables.
- A `read` function that raises stops the loop with the original exception, visible in the app logs.

## License

MPL-2.0. See the `LICENSE` file at the repository root and the SPDX headers in the source files.

# Ambient Light Vars API

`from ambient_labs.ambient_light_vars import AmbientLightVars`

## `Reading`

A `TypedDict` describing one measurement:

| Key | Type | Description |
|-----|------|-------------|
| `lux` | `float` | Illuminance in lux, rounded to one decimal, never negative |
| `state` | `str` | `"dark"` when `lux` is below `threshold`, `"bright"` otherwise |
| `threshold` | `float` | Threshold in lux used for this reading |

## `AmbientLightVars`

A brick (`@brick`): the App Lab framework calls `start()`, then `loop()` repeatedly, then `stop()` when the app exits.

### `AmbientLightVars(read=None, on_reading=None, threshold=None, period_sec=None, label=None)`

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `read` | `Callable[[], float] \| None` | `None` | Function returning the illuminance in lux. When omitted, a slowly drifting simulated value between 0 and 2000 lux is used |
| `on_reading` | `Callable[[Reading], None] \| None` | `None` | Called with every reading taken by the loop |
| `threshold` | `float \| None` | `LIGHT_THRESHOLD_LUX` variable, `100` | Lux below which the environment is dark |
| `period_sec` | `float \| None` | `LIGHT_PERIOD_SEC` variable, `2` | Seconds between two readings of the loop |
| `label` | `str \| None` | `LIGHT_LABEL` variable, `room` | Label printed in front of every reading in the logs |

Raises `ValueError` if `threshold` is negative or `period_sec` is not positive, also when they come from the variables.

### Attributes

- `threshold: float`, `period_sec: float`, `label: str`: the values in use.

### Methods

- `read_once() -> Reading`: takes one reading with the `read` function, stores it as the last reading and returns it. Negative values from `read` are clamped to 0.
- `last_reading() -> Reading | None`: the most recent reading, or `None` before the first one. Thread-safe.
- `start() -> None`, `stop() -> None`: lifecycle hooks called by the framework; they only log.
- `loop() -> None`: takes one reading with `read_once()`, passes it to `on_reading` when set, then sleeps `period_sec` seconds.

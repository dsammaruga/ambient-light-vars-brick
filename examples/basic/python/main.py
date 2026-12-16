# SPDX-FileCopyrightText: Copyright (C) Arduino s.r.l. and/or its affiliated companies
#
# SPDX-License-Identifier: MPL-2.0

from arduino.app_utils import App
from ambient_labs.ambient_light_vars import AmbientLightVars


def on_reading(reading):
    print(f"{light.label}: {reading['lux']} lux -> {reading['state']} (threshold {reading['threshold']})")


light = AmbientLightVars(on_reading=on_reading)

App.run()

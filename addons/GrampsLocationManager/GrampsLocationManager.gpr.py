# Gramps Location Manager (GLM)
# Copyright (C) 2026
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License.

from gramps.gen.plug._pluginreg import register, UNSTABLE, GRAMPLET
from gramps.gen.const import GRAMPS_LOCALE as glocale

print("### GLM: registration file loaded ###")

_ = glocale.translation.sgettext

MODULE_VERSION = "6.1"

register(
    GRAMPLET,
    id="Gramps Location Manager",
    name=_("Gramps Location Manager"),
    description=_("Manage family heritage locations and burial places"),
    status=UNSTABLE,
    fname="location_manager.py",
    height=200,
    gramplet="LocationManager",
    gramplet_title=_("Location Manager"),
    version="0.1.0",
    gramps_target_version=MODULE_VERSION,
)

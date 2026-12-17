"""
/***************************************************************************

 QGIS Geomapfish Locator Plugin
 Copyright (C) 2019 Denis Rouzaud

 ***************************************************************************/

/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

from qgis.core import (
    QgsSettings,
    QgsSettingsEntryColor,
    QgsSettingsEntryInteger,
    QgsSettingsEntryVariant,
)
from qgis.PyQt.QtGui import QColor

from . import SETTINGS_NODE

SERVICES = QgsSettingsEntryVariant(
    "services", SETTINGS_NODE, [], "Geomapfish services searched by the locator"
)
HIGHLIGHT_DURATION = QgsSettingsEntryInteger(
    "highlight_duration", SETTINGS_NODE, 8, "Duration of the highlight of a result, in seconds"
)
POINT_SIZE = QgsSettingsEntryInteger(
    "point_size", SETTINGS_NODE, 20, "Size of the highlighted points"
)
LINE_WIDTH = QgsSettingsEntryInteger(
    "line_width", SETTINGS_NODE, 4, "Width of the highlighted lines"
)
POLYGON_COLOR = QgsSettingsEntryColor(
    "polygon_color",
    SETTINGS_NODE,
    QColor(0, 100, 255, 200),
    "Color of the highlighted polygons",
    allowAlpha=True,
)
POINT_COLOR = QgsSettingsEntryColor(
    "point_color",
    SETTINGS_NODE,
    QColor(255, 255, 50),
    "Color of the highlighted points and lines",
    allowAlpha=False,
)

# where qgissettingmanager stored the settings
OLD_PREFIX = "plugins/geomapfsih_locator_plugin/"


def migrate_settings():
    """Moves the settings stored by qgissettingmanager"""
    for setting in (SERVICES, HIGHLIGHT_DURATION, POINT_SIZE, LINE_WIDTH):
        setting.copyValueFromKey(OLD_PREFIX + setting.name(), True)

    # the colors were lists of strings
    settings = QgsSettings()
    for setting in (POLYGON_COLOR, POINT_COLOR):
        key = OLD_PREFIX + setting.name()
        value = settings.value(key)
        if isinstance(value, (list, tuple)) and len(value) in (3, 4):
            rgba = [int(v) for v in value]
            if not setting.allowAlpha():
                rgba = rgba[:3]
            setting.setValue(QColor(*rgba))
        settings.remove(key)

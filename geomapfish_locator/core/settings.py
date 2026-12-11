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
    QgsSettingsEntryColor,
    QgsSettingsEntryInteger,
    QgsSettingsEntryVariant,
    QgsSettingsTree,
)
from qgis.PyQt.QtGui import QColor

# keep the typo, the existing settings are stored under this name
PLUGIN_NAME = "geomapfsih_locator_plugin"


class Settings:
    instance = None

    def __new__(cls):
        if cls.instance is None:
            cls.instance = super().__new__(cls)

            settings_node = QgsSettingsTree.createPluginTreeNode(pluginName=PLUGIN_NAME)

            cls.services = QgsSettingsEntryVariant("services", settings_node, [])
            cls.highlight_duration = QgsSettingsEntryInteger(
                "highlight_duration", settings_node, 8
            )
            cls.point_size = QgsSettingsEntryInteger("point_size", settings_node, 20)
            cls.line_width = QgsSettingsEntryInteger("line_width", settings_node, 4)
            cls.polygon_color = QgsSettingsEntryColor(
                "polygon_color", settings_node, QColor(0, 100, 255, 200), allowAlpha=True
            )
            cls.point_color = QgsSettingsEntryColor(
                "point_color", settings_node, QColor(255, 255, 50), allowAlpha=False
            )

            for color in (cls.polygon_color, cls.point_color):
                migrate_color(color)

        return cls.instance


def migrate_color(setting: QgsSettingsEntryColor):
    """qgissettingmanager stored the colors as lists of strings"""
    value = setting.valueAsVariant()
    if isinstance(value, (list, tuple)) and len(value) in (3, 4):
        rgba = [int(v) for v in value]
        if not setting.allowAlpha():
            rgba = rgba[:3]
        setting.setValue(QColor(*rgba))

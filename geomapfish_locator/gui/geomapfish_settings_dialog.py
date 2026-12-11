# -----------------------------------------------------------
#
# QGIS Geomapfish Locator Plugin
# Copyright (C) 2018 Denis Rouzaud
#
# -----------------------------------------------------------
#
# licensed under the terms of GNU GPL 2
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along
# with this program; if not, write to the Free Software Foundation, Inc.,
# 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
#
# ---------------------------------------------------------------------

import os

from qgis.gui import QgsSettingsColorButtonWrapper, QgsSettingsIntegerSpinBoxWrapper
from qgis.PyQt.QtWidgets import QDialog
from qgis.PyQt.uic import loadUiType

from geomapfish_locator.core.settings import Settings

DialogUi, _ = loadUiType(os.path.join(os.path.dirname(__file__), "../ui/geomapfish_settings.ui"))


class GeomapfishSettingsDialog(QDialog, DialogUi):
    def __init__(self, parent=None):
        QDialog.__init__(self, parent)
        self.setupUi(self)
        self.settings = Settings()

        self.wrappers = [
            QgsSettingsIntegerSpinBoxWrapper(
                self.highlight_duration, self.settings.highlight_duration
            ),
            QgsSettingsIntegerSpinBoxWrapper(self.point_size, self.settings.point_size),
            QgsSettingsIntegerSpinBoxWrapper(self.line_width, self.settings.line_width),
            QgsSettingsColorButtonWrapper(self.polygon_color, self.settings.polygon_color),
            QgsSettingsColorButtonWrapper(self.point_color, self.settings.point_color),
        ]
        # the settings are saved when the dialog is accepted
        for wrapper in self.wrappers:
            wrapper.configureAutomaticUpdate(self)

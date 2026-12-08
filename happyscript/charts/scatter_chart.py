#=============================================================================================
# HAPPYSCRIPT - GUI framework for running python scripts in a test or production environment.
# Copyright (C) 2020  -  GNU GPL v3  -  Dekimo Products  -  www.dekimo.com
#
# This program is free software: you can redistribute it and/or modify it under the terms of
# the GNU General Public License as published by the Free Software Foundation, either version
# 3 of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
# without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details : https://www.gnu.org/licenses/.
#=============================================================================================
from .scatter_series import ScatterSeries
from .chart import Chart

class ScatterChart(Chart):

    def add_series(self, name: str) -> ScatterSeries:
        """ Add a new series to the scatter chart.

        Args:
            name (str): Name of the series.  Must be a valid Python identifier.

        Returns:
            ScatterSeries: The newly added series.
        """
        pass

    def get_data_as_text(self) -> str:
        """ Returns the data of all series as text.
        """
        pass
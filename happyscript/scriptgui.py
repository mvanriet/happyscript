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
import wx
import threading
from .scriptexceptions import ScriptUserAbortException
from .forms.form_askimage import FormAskImage
from .forms.form_askchoice import FormAskChoice
from .forms.form_stop import FormStop
from .charts.histogram_chart import HistogramChart
from .charts.scatter_chart import ScatterChart
from .charts.time_chart import TimeChart
from .charts.matplotlib_chart import MatPlotLibChart
from .charts.chart import Chart

class ScriptGui:
    """ Object with various functions to interact with the user / operator.
    """

    def __init__(self, mngr):
        pass

    def ask(self, message: str, default_value: str='') -> str:
        """ Asks user feedback using a text field.

        This function will display a dialog with a text input field to the user.
        The user can either enter text and press OK, or cancel the dialog.

        Args:
            message (str): The message to display to the user.
            default_value (str): Optional. The default text to show in the input field.

        Returns:
            The text entered by the user.

        Raises:
            ScriptUserAbortException: If the user cancels the dialog or does not provide a value.
        """
        pass

    def ask_number(self, message: str, default_value: int=None) -> int:
        """ Ask user feedback using a numeric field.

        Args:
            message (str): The message to display to the user.
            default_value (int): Optional. The default number to show in the input field.

        Returns:
            The number entered by the user.

        Raises:
            ScriptUserAbortException: If the user cancels the dialog or does not provide a value.
        """
        pass

    def ask_yesno(self, message: str, cancel: bool=False) -> bool:
        """ Ask for user feedback using a yes/no question.
            Cancel button is optional.  It will raise an exception.

        Args:
            message (str): The message to display to the user.
            cancel (bool): Optional. Set True if a cancel button must be shown.

        Returns:
            bool: True for 'yes', False for 'no'.

        Raises:
            ScriptUserAbortException: If the user cancels the dialog.
        """
        pass

    def ask_image(self, message: str, filename: str, arrow_pos=None, yesno=False, cancel=False, numeric=False):
        """ Ask user feedback while showing a picture.
        Feedback could be a text, numeric value or yes/no.  An arrow can be drawn on the image to point the
        user to something.  The entire dialog and the image is automatically scaled to fit the screen.  No
        need to make the image in a certain resolution.  A cancel button may be shown.  When pressed,
        an exception will be raised.

        Args:    
            message (str):   Message for user.  Use LF to make a multi-line message.
            filename (str):  Path to filename of image to show.  JPG, PNG, GIF, BMP are supported.
            arrow_pos (tuple):  Tuple containing pixel-coordinates for the array to point to.  None
                              if no arrow must be shown.
            yesno (bool):      Set True if it must be just a yes/no value
            cancel (bool):     Set True if a cancel button must be shown
            numeric (bool):    Set True if the value entered must be numeric
            
        Returns:
            For yes/no : True if 'yes' is pressed, otherwise False
            For text field : string value of text field
            For numeric : floating point value
        """
        pass

    def ask_choice(self, message: str, choices: list, do_assert: bool=True) -> int:
        """ Ask user to select option from a list

        Args:            
            message (str):   Message for user.  Use LF to make a multi-line message.
            choices (list):  List of strings to choose from
            do_assert (bool): Upon cancel, throw an assertion.  Otherwise returns -1.
            
        Returns:
            Number of selected choice (first=0), or -1 upon cancel
        """
        pass

    def ask_open_file(self, message, wildcard):
        """ Ask user to select a file with a filedialog

        Args:
            message (str):  Message for user. Use LF to make a multi-line message.
            wildcard (str): Wildcard for file dialog, to select a specific type of file (e.g .zip files)

        Returns:
            Pathname to the file selected, or None if cancelled
        """
        pass

    def show_stop_dialog(self, message=None):
        """ Shows a non-modal form that stays on top.

        The form contains a button to stop the actively running script(s), which is equivalent to the
        'Stop script' button in the script treeview.
        Use this when performing long-running actions that you want to run until the user decides to stop them.

        Note that the dialog will not close when 'Stop' is pressed; it can be closed by calling close_stop_dialog().
        It is also automatically closed when a script ends.

        You can call show_stop_dialog() multiple times to update the message, e.g. to indicate to the user
        what steps your script is currently performing.

        Args:
            message (str): Message to display in the stop dialog.

        See also:
            [close_stop_dialog()][happyscript.scriptgui.ScriptGui.close_stop_dialog]
        """
        pass

    def close_stop_dialog(self):
        """ Closes the stop dialog, if any.

        Is always called automatically when a script ends.

        See also:
            [show_stop_dialog()][happyscript.scriptgui.ScriptGui.show_stop_dialog]
        """
        pass

    def add_scatter_chart(self, name) -> ScatterChart:
        """ Adds a scatter chart to the main dialog.

        After creation, data series can be added to it, and then points can be added to the series.

        Args:
            name (str): The name to show on the tab of the chart in the 'Charts' dialog.

        Returns:
            ScatterChart: The created ScatterChart object.

        """
        pass

    def add_time_chart(self, name) -> TimeChart:
        """ Adds a time chart to the main dialog.

        After creation, data series can be added to it, and then points can be added to the series.

        Args:
            name (str): The name to show on the tab of the chart in the 'Charts' dialog.

        Returns:
            TimeChart: The created TimeChart object.
        """
        pass

    def add_histogram(self, name: str, binsize: float) -> HistogramChart:
        """ Adds a histogram chart to the main dialog.

        After creation, data series can be added to it, and then values can be added that will
        be grouped into the defined bins.

        Args:
            name (str): The name to show on the tab of the chart in the 'Charts' dialog.
            binsize (float): The size of the bins for the histogram.

        Returns:
            HistogramChart: The created HistogramChart object.
        """
        pass

    def add_matplotlib(self, name: str) -> MatPlotLibChart:
        """ Adds a matplotlib chart.

        This is still a bit experimental, and may not always work and may even crash HappyScript.
        See the examples for usage details.

        Args:
            name (str): The name to show on the tab of the chart in the 'Charts' dialog.

        Returns:
            MatPlotLibChart: The created MatPlotLibChart object.
        """
        pass

    def get_chart(self, name: str) -> Chart:
        """ Returns an object representing a previously defined chart.

        You must make sure that the chart with the given name is the type of chart that you expect.
        It would probably better to have 'get_chart' methods for the different types of charts.

        Args:
            name (str): The name of the chart to retrieve.

        Returns:
            Chart: The chart object, or None if the given chart was not yet defined.
        """
        pass

    def delete_chart(self, name: str):
        """ Deletes the chart with the give name.

        Args:
            name (str): The name of the chart to delete.
        """
        pass
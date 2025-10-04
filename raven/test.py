"""
This module provides a Test class for unit testing the raven.plot library.
It allows for checking various properties of plots, axes, and data, such as existence, dimensionality, and matching data values.
"""

from typing import List, Optional

import numpy as np
from raven import parser, plot
from raven.parser import Axis, BarAxis, ErrorbarAxis, Plot, PlotType, ScatterAxis


class TestError(RuntimeError):
    """Custom exception for runtime errors in the test. This usually indicates a wrong usage of the test class."""


class Test:
    """
    # Test
    This Class contains function to write unit tests for the `raven` library.

    The methods are names by subject (sub subject) and then action e.g.: errorbar_data_matches

    ## Naming Conventions for Methods and Properties
    Methods follow a structured naming convention in the form `<subject>_<sub-subject>_<action>`. The subject identifies the primary object of the method (e.g., `plot`, `axis`, `errorbar`), while the optional sub-subject provides an refinement of the subject (e.g., `data`, `labels`). The action describes the operation being performed (e.g., `matches`, `exists`, `contains`). For example, in the method `errorbar_data_matches`, `errorbar` is the subject, `data` is the sub-subject, and `matches` is the action. Properties are named after the subject (and optional sub-subject) they expose, without an action.
    """

    def __init__(self, plots: Optional[List[parser.Plot]] = None):
        """
        Initialize a new Test instance.

        Parameters
        ----------
        plots : Optional[List[parser.Plot]]
            An optional list of plots to initialize the test with. If None, us the setup method instead.
        """
        if plots is None:
            plots = []
        self.__plots: List[parser.Plot] = plots
        self.__plot_index: int = 0
        self.__axis_index: int = 0

    def setup(self, solution):
        """
        Sets up the test with the provided student solution.

        Parameters
        ----------
        solution: Callable
            The student solution that is tested. This should be a callback function that calls the student solution with the required parameters.

        Raises
        ------
        TestError
            If the student solution is not callable.

        Examples
        --------
        >>> t = Test()
        >>> t.setup(lambda: solution_that_is_definded_above(param_1_defined_above, param_2_defined_above))
        """
        self.__clear()
        if not callable(solution):
            raise TestError("Student solution is not callable")
        solution()
        my_parser = parser.Parser(plot.ROOT_NODE)
        self.__plots = my_parser.parse()

    def __clear(self):
        """
        Resets the test state from the custom plotting library.
        """
        plot.clear_root_node()
        plot.close()

    @property
    def __current_axis(self) -> Axis:
        return self.__current_plot.axis[self.__axis_index]

    @property
    def __current_plot(self) -> Plot:
        return self.__plots[self.__plot_index]

    @property
    def __current_scatter_axis(self) -> ScatterAxis:
        axis = self.__current_plot.axis[self.__axis_index]
        if not isinstance(axis, ScatterAxis):
            raise TestError("Expected a scatter plot")
        return axis

    @property
    def __current_errorbar_axis(self) -> ErrorbarAxis:
        axis = self.__current_plot.axis[self.__axis_index]
        if not isinstance(axis, ErrorbarAxis):
            raise TestError("Expected a errorbar plot")
        return axis

    @property
    def __current_bar_axis(self) -> BarAxis:
        axis = self.__current_plot.axis[self.__axis_index]
        if not isinstance(axis, BarAxis):
            raise TestError("Expected a bar plot")
        return axis

    @property
    def plot_exists(self) -> bool:
        """
        Check if the solution contains at least one plot.

        Returns
        -------
        bool
            True if at least one plot was found by the plotting library.
        """
        return len(self.__plots) > 0

    def axis_next(self) -> bool:
        """
        This method checks if there is another axis and skips to the next axis if that is the case.

        Returns
        -------
        bool
            True if another axis is available.
        """

        if self.__axis_index < len(self.__current_plot.axis) - 1:
            self.__axis_index += 1
            return True
        return False

    def plot_next(self) -> bool:
        """
        This method checks if there is another plot and skips to the next plot if that is the case.

        Returns
        -------
        bool
            True if another plot is available.
        """

        self.__plot_index += 1
        self.__axis_index = 0
        return self.__plot_index < len(self.__plots)

    def next(self) -> bool:
        """
        This method first checks if there is another axis and skips to the next axis if that is the case.
        If no further axis is found for the plot it skips to the next plot if a next one is available.

        Returns
        -------
        bool
            True if another axis or plot is available.
        """

        if self.axis_next():
            return True
        return self.plot_next()

    @property
    def plot_count(self) -> int:
        """
        int: Count of plots.

        This is the total number of plots.
        """

        return len(self.__plots)

    @property
    def axis_count(self) -> int:
        """
        int: Count of axis for current plot.

        This is the total number of axis in the current plot.
        """

        return len(self.__current_plot.axis)

    @property
    def type(self) -> PlotType:
        """
        PlotType: Type of the current plot.

        This is the PlotType of the current plot and the current axis.
        """
        return self.__current_axis.type

    @property
    def type_is_scatter(self) -> bool:
        """
        Check if the plot type of the current plot is of type scatter.

        Returns
        -------
        bool
            True if the plot type of the current plot is scatter.
        """
        return (
            self.__current_plot.axis[self.__axis_index].type == parser.PlotType.SCATTER
        )

    @property
    def type_is_errorbar(self) -> bool:
        """
        Check if the plot type of the current plot is of type errorbar.
        
        Returns
        -------
        bool
            True if the plot type of the current plot is errorbar.
        """
        return (
            self.__current_plot.axis[self.__axis_index].type == parser.PlotType.ERRORBAR
        )

    @property
    def type_is_bar(self) -> bool:
        """
        Check if the plot type of the current plot is of type bar.
        
        Returns
        -------
        bool
            True if the plot type of the current plot is bar.
        """
        return self.__current_plot.axis[self.__axis_index].type == parser.PlotType.BAR

    def scatter_data_matches(self, pairs, error):
        """
        This method checks if the data matches the provided pairs.
        It compares the x and y data points of the current scatter plot with the provided pairs, ignoring the order of the data points.
        
        Parameters
        ----------
        pairs: List[tuple]
            A list of tuples containing the x and y data points to compare against the current scatter plot.
        error: float
            The maximum allowed error for the comparison of the data points.
            
        Raises
        ------
        TestError
            If the current plot is not a scatter plot.
            
        Returns
        -------
        bool
            True if the data matches the provided pairs within the specified error, False otherwise.
        """
        axis = self.__current_scatter_axis

        my_pairs = sorted(zip(axis.xdata, axis.ydata))
        sorted_pairs = sorted(pairs)

        original_shape = np.array(list(zip(axis.xdata, axis.ydata))).shape
        provided_shape = np.array(pairs).shape
        if original_shape != provided_shape:
            return False

        for my_pair, pair in zip(my_pairs, sorted_pairs):
            delta_x = np.abs(my_pair[0] - pair[0])
            delta_y = np.abs(my_pair[1] - pair[1])
            if delta_x > error or delta_y > error:
                return False

        return True

    def bar_data_matches(self, values, error):
        """
        This method checks if the data matches the provided values for a bar plot.
        It compares the y data points of the current bar plot with the provided values, ignoring the order of the data points.
        
        Parameters
        ----------
        values: List[float]
            A list of y data points to compare against the current bar plot.
        error: float
            The maximum allowed error for the comparison of the data points.
            
        Raises
        ------
        TestError
            If the current plot is not a bar plot.
            
        Returns
        -------
        bool
            True if the data matches the provided values within the specified error, False otherwise.
        """
        axis = self.__current_bar_axis

        if np.array(axis.y).shape != np.array(values).shape:
            return False

        sorted_real_values = sorted(axis.y)
        sorted_values = sorted(values)

        for real_value, value in zip(sorted_real_values, sorted_values):
            delta = np.abs(real_value - value)
            if delta > error:
                return False

        return True

    def errorbar_data_matches(self, values, error):
        """
        This method checks if the data matches the provided values for an errorbar plot.
        It compares the y data points of the current errorbar plot with the provided values, ignoring the order of the data points.
        Parameters
        ----------
        values: List[float]
            A list of y data points to compare against the current errorbar plot.
        error: float
            The maximum allowed error for the comparison of the data points.
        Raises
        ------
        TestError
            If the current plot is not an errorbar plot.
        Returns
        -------
        True if the data matches the provided values within the specified error, False otherwise.
        """
        axis = self.__current_errorbar_axis

        if np.array(axis.y).shape != np.array(values).shape:
            return False

        sorted_real_values = sorted(axis.y)
        sorted_values = sorted(values)

        for real_value, value in zip(sorted_real_values, sorted_values):
            r = np.array(real_value)
            v = np.array(value)
            for i in enumerate(r.shape):
                delta = np.abs(r[i] - v[i])
                if delta > error:
                    return False

        return True

    def errorbar_yerr_matches(self, test_values, error, sort=True):
        """
        This method checks if the yerr values of the current errorbar plot match the provided test values.
        It compares the yerr values of the current errorbar plot with the provided test values, ignoring the order of the data points by default.
        Parameters
        ----------
        test_values: List[float]
            A list of yerr values to compare against the current errorbar plot.
        error: float
            The maximum allowed error for the comparison of the yerr values.
        sort: bool
            If True, the method will sort the provided test values and the yerr values of the current errorbar plot before comparing them.
        Raises
        ------
        TestError
            If the current plot is not an errorbar plot.
        Returns
        -------
            True if the yerr values match the provided test values within the specified error, False otherwise.
        """
        axis = self.__current_errorbar_axis

        if np.array(axis.yerr).shape == (2,) + np.array(test_values).shape:
            if sort:
                test_values = sorted(test_values)
                original_values = [sorted(value) for value in axis.yerr]
            else:
                original_values = axis.yerr
            test_values = [test_values, test_values]

        elif np.array(axis.yerr).shape == np.array(test_values).shape:
            original_values = sorted(axis.yerr)
            test_values = sorted(test_values)
        else:
            # dimensionality is invalid
            return False

        for original_value, test_value in zip(original_values, test_values):
            original_value = np.array(original_value)
            real_value = np.array(test_value)

            # check if original value is an array
            if original_value.shape:
                for index in range(original_value.shape[0]):
                    delta = np.abs(original_value[index] - real_value[index])
                    if delta > error:
                        return False
            else:
                delta = np.abs(original_value - real_value)
                if delta > error:
                    return False

        return True

    def errorbar_labels_match(self, values):
        """
        This method checks if the labels of the current errorbar plot match the provided values.
        It compares the labels of the current errorbar plot with the provided values, ignoring the order of the data points.
        Parameters
        ----------
        values: List[str]
            A list of labels to compare against the current errorbar plot.
        Raises
        ------
        TestError
            If the current plot is not an errorbar plot.
        Returns
        -------
        (bool, str)
            A tuple containing a boolean indicating whether the labels match and an empty string if they do, or a string with the first non-matching word if they do not.
        """
        axis = self.__current_errorbar_axis

        if np.array(axis.labels).shape != np.array(values).shape:
            return (False, "")

        sorted_real_values = sorted(axis.labels)
        sorted_values = sorted(values)

        for real_value, value in zip(sorted_real_values, sorted_values):
            words = value.split()
            for word in words:
                if word.lower() not in str(real_value).lower():
                    return (False, words)
        return (True, "")

    def bar_yerr_matches(self, test_values, error: float = 0.02, sort: bool = True):
        """
        This method checks if the yerr values of the current bar plot match the provided test values.
        It compares the yerr values of the current bar plot with the provided test values, ignoring the order of the data points by default.
        Parameters
        ----------
        test_values: List[float]
            A list of yerr values to compare against the current bar plot.
        error: float
            The maximum allowed error for the comparison of the yerr values.
        sort: bool
            If True, the method will sort the provided test values and the yerr values of the current bar plot before comparing them.
        Raises
        ------
        TestError
            If the current plot is not a bar plot.
        Returns
        -------
        bool
            True if the yerr values match the provided test values within the specified error, False otherwise.
        """
        axis = self.__current_bar_axis

        if np.array(axis.yerr).shape == (2,) + np.array(test_values).shape:
            if sort:
                test_values = sorted(test_values)
                original_values = [sorted(value) for value in axis.yerr]
            else:
                original_values = axis.yerr
            test_values = [test_values, test_values]

        elif np.array(axis.yerr).shape == np.array(test_values).shape:
            original_values = sorted(axis.yerr)
            test_values = sorted(test_values)
        else:
            # dimensionality is invalid
            return False

        for original_value, test_value in zip(original_values, test_values):
            original_value = np.array(original_value)
            real_value = np.array(test_value)

            # check if original value is an array
            if original_value.shape:
                for index in range(original_value.shape[0]):
                    delta = np.abs(original_value[index] - real_value[index])
                    if delta > error:
                        return False
            else:
                delta = np.abs(original_value - real_value)
                if delta > error:
                    return False

        return True

    @property
    def errorbar_labels_empty(self):
        """
        This property checks if the labels of the current errorbar plot are empty.
        Raises
        ------
        TestError
            If the current plot is not an errorbar plot.
        Returns
        -------
        bool
            True if the labels of the current errorbar plot are empty, False otherwise.
        """
        axis = self.__current_errorbar_axis

        # if labels is None
        if not np.array(axis.labels).shape:
            return True

        # if labels is empty
        if np.array(axis.labels).shape == (0,):
            return True

        for label in axis.labels:
            if not label:
                return True

        return False

    @property
    def bar_labels_empty(self):
        """
        This property checks if the labels of the current bar plot are empty.
        Raises
        ------
        TestError
            If the current plot is not a bar plot.
        Returns
        -------
        bool
            True if the labels of the current bar plot are empty, False otherwise.
        """
        axis = self.__current_bar_axis

        # if labels is None
        if not np.array(axis.labels).shape:
            return True

        # if labels is empty
        if np.array(axis.labels).shape == (0,):
            return True

        for label in axis.labels:
            if not label:
                return True

        return False

    def bar_labels_match(self, test_values, sort=True):
        """
        This method checks if the labels of the current bar plot match the provided test values.
        It compares the labels of the current bar plot with the provided test values, ignoring the order of the data points by default.
        Parameters
        ----------
        test_values: List[str]
            A list of labels to compare against the current bar plot.
        sort: bool
            If True, the method will sort the provided test values and the labels of the current bar plot before comparing them.
        Raises
        ------
        TestError
            If the current plot is not a bar plot.
        Returns
        -------
        (bool, str)
            A tuple containing a boolean indicating whether the labels match and an empty string if they do, or a string with the first non-matching word if they do not.
        """
        axis = self.__current_bar_axis

        if np.array(axis.labels).shape != np.array(test_values).shape:
            return (False, "")

        original_values = axis.labels

        if sort:
            original_values = sorted(axis.labels)
            test_values = sorted(test_values)

        for real_value, value in zip(original_values, test_values):
            words = value.split()
            for word in words:
                if word.lower() not in str(real_value).lower():
                    return (False, words)
        return (True, "")

    @property
    def errorbar_labels(self):
        """
        This property returns the labels of the current errorbar plot as a numpy array.
        """
        return np.array(self.__current_errorbar_axis.labels)

    @property
    def bar_labels(self):
        """
        This property returns the labels of the current bar plot as a numpy array.
        """
        return np.array(self.__current_bar_axis.labels)

    @property
    def title_exists(self):
        """
        This property returns whether the title of the current plot exists (is not empty).
        """
        return self.__current_plot.title != ""

    def x_label_contains(self, words):
        """
        This method checks if the x axis label contains all the provided words.
        Parameters
        ----------
        words: List[str]
            A list of words to check if they are contained in the x axis label.
        Returns
        -------
        (bool, str)
            A tuple containing a boolean indicating whether the x axis label contains all the provided words and an empty string if it does, or a string with the first non-matching word if it does not.
        """
        for word in words:
            if word.lower() not in self.x_label.lower():
                return (False, word)
        return (True, "")

    def y_label_contains(self, words):
        """
        This method checks if the y axis label contains all the provided words.
        Parameters
        ----------
        words: List[str]
            A list of words to check if they are contained in the y axis label.
        Returns
        -------
        (bool, str)
            A tuple containing a boolean indicating whether the y axis label contains all the provided words and an empty string if it does, or a string with the first non-matching word if it does not.
        """
        for word in words:
            if word.lower() not in self.y_label.lower():
                return (False, word)
        return (True, "")

    def title_contains(self, words):
        """
        This method checks if the title contains all the provided words.
        Parameters
        ----------
        words: List[str]
            A list of words to check if they are contained in the title.
        Returns
        -------
        (bool, str)
            A tuple containing a boolean indicating whether the title contains all the provided words and an empty string if it does, or a string with the first non-matching word if it does not.
        """
        for word in words:
            if word.lower() not in self.title.lower():
                return (False, word)
        return (True, "")

    @property
    def x_label(self):
        """
        This property returns the x axis label of the current plot.
        """
        return self.__current_plot.xlabel

    @property
    def y_label(self):
        """
        This property returns the y axis label of the current plot.
        """
        return self.__current_plot.ylabel

    @property
    def title(self):
        """
        This property returns the title of the current plot.
        """
        return self.__current_plot.title

    @property
    def scatter_dimensionality(self):
        """
        This property returns the dimensionality of the current scatter plot as a tuple of shapes for x and y data.
        """
        axis = self.__current_scatter_axis

        real_x_shape = np.array(axis.xdata).shape
        real_y_shape = np.array(axis.ydata).shape

        return (real_x_shape, real_y_shape)

    @property
    def errorbar_dimensionality(self):
        """
        This property returns the dimensionality of the current errorbar plot as a tuple of shapes for x, y, and yerr data.
        """
        axis = self.__current_errorbar_axis
        real_x_shape = np.array(axis.labels).shape
        return real_x_shape

    @property
    def bar_dimensionality(self):
        """
        This property returns the dimensionality of the current bar plot as a tuple of shapes for x and y data.
        """
        axis = self.__current_bar_axis
        real_x_shape = np.array(axis.labels).shape
        return real_x_shape

    @property
    def x_label_exists(self):
        """
        This property checks if the x axis label of the current plot exists (is not empty).
        """
        return self.__current_plot.xlabel != ""

    @property
    def y_label_exists(self):
        """
        This property checks if the y axis label of the current plot exists (is not empty).
        """
        return self.__current_plot.ylabel != ""

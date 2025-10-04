"""
This module contains wrapper functions for matplotlib to interface with the testing framework.
"""

from enum import Enum
from typing import Any, List

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes


class Method(Enum):
    """
    Enumeration of matplotlib method types tracked by the plotting framework.
    
    This enum defines all the matplotlib plotting methods that are intercepted
    and tracked by the raven wrapper system for testing purposes.
    """
    ERRORBAR = "errorbar"
    SCATTER = "scatter"
    BAR = "bar"
    PLOT = "plot"
    LEGEND = "LEGEND"
    AXIS = "axis"
    YLABEL = "ylabel"
    XLABEL = "xlabel"
    XTICKS = "xticks"
    YTICKS = "yticks"
    TITLE = "title"
    SHOW = "show"
    SUBPLOT = "subplot"
    FIGURE = "figure"
    TIGHT_LAYOUT = "tight_layout"
    GRID = "grid"
    ROOT = "root"  # This is only used for the tree root


class CallNode:
    """
    Represents a node in the call tree that tracks matplotlib function calls.
    
    Each CallNode represents a single matplotlib function call and its parameters,
    allowing the testing framework to reconstruct and analyze the plotting operations.
    
    Attributes
    ----------
    children : List[CallNode]
        Child nodes representing nested plotting operations.
    method : Method
        The matplotlib method that was called.
    args : tuple
        Positional arguments passed to the matplotlib method.
    kwds : dict[str, Any]
        Keyword arguments passed to the matplotlib method.
    parent : CallNode
        The parent node in the call tree.
    """
    def __init__(
        self,
        method: Method,
        args: tuple,
        kwds: dict[str, Any],
        parent,
    ) -> None:
        """
        Initialize a new CallNode.
        
        Parameters
        ----------
        method : Method
            The matplotlib method type.
        args : tuple
            Positional arguments passed to the method.
        kwds : dict[str, Any]
            Keyword arguments passed to the method.
        parent : CallNode
            The parent node in the call tree.
        """
        self.children: List[CallNode] = []
        self.method: Method = method
        self.args: tuple = args
        self.kwds: dict[str, Any] = kwds
        self.parent: CallNode = parent

    def add_child(self, child) -> None:
        """
        Add a child node to this node.
        
        Parameters
        ----------
        child : CallNode
            The child node to add.
        """
        self.children.append(child)

    def print_tree(self, level: int = 0) -> None:
        """
        Print a visual representation of the call tree.
        
        Parameters
        ----------
        level : int, optional
            The indentation level for the current node (default: 0).
        """
        print("---" * level + str(self.method) + str(self.args) + str(self.kwds))
        for child in self.children:
            child.print_tree(level + 1)


ROOT_NODE = CallNode(Method.ROOT, (), {}, None)
CURRENT_ROOT = ROOT_NODE


def close():
    """Close all matplotlib figures."""
    plt.close()


def clear_root_node():
    """
    Reset the call tree to its initial state.
    
    This function creates a new root node and resets the current root pointer,
    effectively clearing all tracked plotting operations.
    """
    global ROOT_NODE, CURRENT_ROOT
    ROOT_NODE = CallNode(Method.ROOT, (), {}, None)
    CURRENT_ROOT = ROOT_NODE


class Subplot:
    """
    Wrapper class for matplotlib Axes that tracks method calls.
    
    This class provides a testing-friendly interface to matplotlib subplot operations
    by intercepting method calls and recording them in the call tree while still
    executing the actual matplotlib operations.
    
    Attributes
    ----------
    ax : Axes
        The underlying matplotlib Axes object.
    parent_node : CallNode
        The parent node in the call tree where subplot operations are recorded.
    """
    def __init__(self, ax: Axes, parent_node: CallNode):
        """
        Initialize a new Subplot wrapper.
        
        Parameters
        ----------
        ax : Axes
            The matplotlib Axes object to wrap.
        parent_node : CallNode
            The parent node in the call tree.
        """
        self.ax: Axes = ax
        self.parent_node: CallNode = parent_node

    def errorbar(self, *args, **kwds):
        """
        Create an errorbar plot and record the operation.
        
        Parameters
        ----------
        *args
            Positional arguments passed to matplotlib's errorbar function.
        **kwds
            Keyword arguments passed to matplotlib's errorbar function.
        """
        self.parent_node.add_child(
            CallNode(Method.ERRORBAR, args, kwds, self.parent_node)
        )
        self.ax.errorbar(*args, **kwds)

    def bar(self, *args, **kwds):
        """
        Create a bar plot and record the operation.
        
        Parameters
        ----------
        *args
            Positional arguments passed to matplotlib's bar function.
        **kwds
            Keyword arguments passed to matplotlib's bar function.
        """
        self.parent_node.add_child(CallNode(Method.BAR, args, kwds, self.parent_node))
        self.ax.bar(*args, **kwds)

    def scatter(self, *args, **kwds):
        """
        Create a scatter plot and record the operation.
        
        Parameters
        ----------
        *args
            Positional arguments passed to matplotlib's scatter function.
        **kwds
            Keyword arguments passed to matplotlib's scatter function.
        """
        self.parent_node.add_child(
            CallNode(Method.SCATTER, args, kwds, self.parent_node)
        )
        self.ax.scatter(*args, **kwds)

    def set_ylabel(self, *args, **kwds):
        """
        Set the y-axis label and record the operation.
        
        Parameters
        ----------
        *args
            Positional arguments passed to matplotlib's set_ylabel function.
        **kwds
            Keyword arguments passed to matplotlib's set_ylabel function.
        """
        self.parent_node.add_child(
            CallNode(Method.YLABEL, args, kwds, self.parent_node)
        )
        self.ax.set_ylabel(*args, **kwds)

    def set_xlabel(self, *args, **kwds):
        """
        Set the x-axis label and record the operation.
        
        Parameters
        ----------
        *args
            Positional arguments passed to matplotlib's set_xlabel function.
        **kwds
            Keyword arguments passed to matplotlib's set_xlabel function.
        """
        self.parent_node.add_child(
            CallNode(Method.XLABEL, args, kwds, self.parent_node)
        )
        self.ax.set_xlabel(*args, **kwds)

    def set_title(self, *args, **kwds):
        """
        Set the subplot title and record the operation.
        
        Parameters
        ----------
        *args
            Positional arguments passed to matplotlib's set_title function.
        **kwds
            Keyword arguments passed to matplotlib's set_title function.
        """
        self.parent_node.add_child(CallNode(Method.TITLE, args, kwds, self.parent_node))
        self.ax.set_title(*args, **kwds)


class Figure:
    """
    Wrapper class for matplotlib Figure that tracks subplot creation.
    
    This class provides a testing-friendly interface to matplotlib figure operations
    by intercepting subplot creation and recording them in the call tree.
    
    Attributes
    ----------
    figure : matplotlib.figure.Figure
        The underlying matplotlib Figure object.
    subplots : list
        List of Subplot wrappers created by this figure.
    parent_node : CallNode
        The parent node in the call tree where figure operations are recorded.
    """
    def __init__(self, fig, parent_node):
        """
        Initialize a new Figure wrapper.
        
        Parameters
        ----------
        fig : matplotlib.figure.Figure
            The matplotlib Figure object to wrap.
        parent_node : CallNode
            The parent node in the call tree.
        """
        self.figure = fig
        # TODO: is the subplots variable required???
        self.subplots: list = []
        self.parent_node: CallNode = parent_node

    def add_subplot(self, *args, **kwds):
        """
        Add a subplot to the figure and record the operation.
        
        Parameters
        ----------
        *args
            Positional arguments passed to matplotlib's add_subplot function.
        **kwds
            Keyword arguments passed to matplotlib's add_subplot function.
            
        Returns
        -------
        Subplot
            A wrapped subplot object that tracks plotting operations.
        """
        ax = self.figure.add_subplot(*args, **kwds)
        node = CallNode(Method.SUBPLOT, args, kwds, self.parent_node)
        self.parent_node.add_child(node)
        new_subplot = Subplot(ax, node)
        self.subplots.append(new_subplot)
        return new_subplot


def subplots(*args, **kwds):
    """
    Create a figure and subplots with call tracking.
    
    This function wraps matplotlib's subplots function to provide call tree tracking
    while maintaining the same interface and functionality.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's subplots function.
    **kwds
        Keyword arguments passed to matplotlib's subplots function.
        
    Returns
    -------
    tuple
        A tuple containing (Figure, Subplot) or (Figure, array of Subplots)
        depending on the number of subplots requested.
    """
    fig, axes = plt.subplots(*args, **kwds)

    if isinstance(axes, Axes):
        figure_node = CallNode(Method.FIGURE, (), {}, CURRENT_ROOT)
        CURRENT_ROOT.add_child(figure_node)
        subplot_node = CallNode(Method.SUBPLOT, (), {}, figure_node)
        figure_node.add_child(subplot_node)
        s = Subplot(axes, subplot_node)
        return Figure(fig, figure_node), s

    ax = np.ndarray(axes.shape, Subplot)
    figure_node = CallNode(Method.FIGURE, (), {}, CURRENT_ROOT)
    CURRENT_ROOT.add_child(figure_node)
    if len(axes.shape) == 1:
        for row in range(axes.shape[0]):
            a = axes[row]
            subplot_node = CallNode(Method.SUBPLOT, (), {}, figure_node)
            figure_node.add_child(subplot_node)
            ax[row] = Subplot(a, subplot_node)
        return Figure(fig, figure_node), ax

    for row in range(axes.shape[0]):
        for col in range(axes.shape[1]):
            subplot_node = CallNode(Method.SUBPLOT, (), {}, figure_node)
            figure_node.add_child(subplot_node)
            ax[row, col] = Subplot(axes[row, col], subplot_node)
    return Figure(fig, figure_node), ax


def subplot(*args, **kwds):
    """
    Add a subplot to the current figure with call tracking.
    
    This function wraps matplotlib's subplot function and manages the call tree
    context for subplot operations.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's subplot function.
    **kwds
        Keyword arguments passed to matplotlib's subplot function.
        
    Raises
    ------
    RuntimeError
        If called when not in a figure context.
    """
    global CURRENT_ROOT

    # if already in a subplot go back to figure node
    if CURRENT_ROOT.method == Method.SUBPLOT:
        CURRENT_ROOT = CURRENT_ROOT.parent

    if CURRENT_ROOT.method != Method.FIGURE:
        raise RuntimeError("Adding a subplot is only supported on a figure")

    plt.subplot(*args, **kwds)

    subplot_node = CallNode(Method.SUBPLOT, args, kwds, CURRENT_ROOT)
    CURRENT_ROOT.add_child(subplot_node)
    CURRENT_ROOT = subplot_node


def figure(*args, **kwds):
    """
    Create a new figure with call tracking.
    
    This function wraps matplotlib's figure function and updates the call tree
    context to track operations on the new figure.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's figure function.
    **kwds
        Keyword arguments passed to matplotlib's figure function.
        
    Returns
    -------
    Figure
        A wrapped figure object that tracks subplot creation.
    """
    global CURRENT_ROOT
    fig = plt.figure(*args, **kwds)
    node = CallNode(Method.FIGURE, args, kwds, CURRENT_ROOT)
    CURRENT_ROOT.add_child(node)
    CURRENT_ROOT = node
    return Figure(fig, node)


def errorbar(*args, **kwds):
    """
    Create an errorbar plot with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's errorbar function.
    **kwds
        Keyword arguments passed to matplotlib's errorbar function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.ERRORBAR, args, kwds, CURRENT_ROOT))
    plt.errorbar(*args, **kwds)


def bar(*args, **kwds):
    """
    Create a bar plot with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's bar function.
    **kwds
        Keyword arguments passed to matplotlib's bar function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.BAR, args, kwds, CURRENT_ROOT))
    plt.bar(*args, **kwds)


def scatter(*args, **kwds):
    """
    Create a scatter plot with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's scatter function.
    **kwds
        Keyword arguments passed to matplotlib's scatter function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.SCATTER, args, kwds, CURRENT_ROOT))
    plt.scatter(*args, **kwds)


def plot(*args, **kwds):
    """
    Create a line plot with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's plot function.
    **kwds
        Keyword arguments passed to matplotlib's plot function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.PLOT, args, kwds, CURRENT_ROOT))
    plt.plot(*args, **kwds)


def legend(*args, **kwds):
    """
    Add a legend to the plot with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's legend function.
    **kwds
        Keyword arguments passed to matplotlib's legend function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.LEGEND, args, kwds, CURRENT_ROOT))
    plt.legend(*args, **kwds)


def axis(*args, **kwds):
    """
    Set axis properties with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's axis function.
    **kwds
        Keyword arguments passed to matplotlib's axis function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.AXIS, args, kwds, CURRENT_ROOT))
    plt.axis(*args, **kwds)


def ylabel(*args, **kwds):
    """
    Set the y-axis label with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's ylabel function.
    **kwds
        Keyword arguments passed to matplotlib's ylabel function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.YLABEL, args, kwds, CURRENT_ROOT))
    plt.ylabel(*args, **kwds)


def xlabel(*args, **kwds):
    """
    Set the x-axis label with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's xlabel function.
    **kwds
        Keyword arguments passed to matplotlib's xlabel function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.XLABEL, args, kwds, CURRENT_ROOT))
    plt.xlabel(*args, **kwds)


def xticks(*args, **kwds):
    """
    Set the x-axis tick locations and labels with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's xticks function.
    **kwds
        Keyword arguments passed to matplotlib's xticks function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.XTICKS, args, kwds, CURRENT_ROOT))
    plt.xticks(*args, **kwds)


def yticks(*args, **kwds):
    """
    Set the y-axis tick locations and labels with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's yticks function.
    **kwds
        Keyword arguments passed to matplotlib's yticks function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.YTICKS, args, kwds, CURRENT_ROOT))
    plt.yticks(*args, **kwds)


def title(*args, **kwds):
    """
    Set the plot title with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's title function.
    **kwds
        Keyword arguments passed to matplotlib's title function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.TITLE, args, kwds, CURRENT_ROOT))
    plt.title(*args, **kwds)


def tight_layout(*args, **kwds):
    """
    Automatically adjust subplot parameters with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's tight_layout function.
    **kwds
        Keyword arguments passed to matplotlib's tight_layout function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.TIGHT_LAYOUT, args, kwds, CURRENT_ROOT))

    plt.tight_layout(*args, **kwds)


def grid(*args, **kwds):
    """
    Configure the grid on the plot with call tracking.
    
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's grid function.
    **kwds
        Keyword arguments passed to matplotlib's grid function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.GRID, args, kwds, CURRENT_ROOT))
    plt.grid(*args, **kwds)


def show(*args, **kwds):
    """
    Display the plot with call tracking.
        
    Parameters
    ----------
    *args
        Positional arguments passed to matplotlib's show function.
    **kwds
        Keyword arguments passed to matplotlib's show function.
    """
    CURRENT_ROOT.add_child(CallNode(Method.SHOW, args, kwds, CURRENT_ROOT))

    # plt.savefig("results/plots/plot.png")
    # plt.show(*args, **kwds)

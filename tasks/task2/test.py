from typing import Callable

from raven import test


def teacher_test(student_solution: Callable):
    t = test.Test()

    t.setup(student_solution)

    # fmt: off
    data = [30.035, 30.206, 40.416, 50.115]
    yerr = [1.518, 1.698, 1.468, 1.594]
    labels = ["pre control", "pre intervention", "post control", "post intervention"]
    # fmt: on

    assert (
        t.plot_exists
    ), "You have not plotted any data yet. Consider adding a plot with `plt.errorbar` or `plt.bar`."

    assert (
        t.type_is_errorbar or t.type_is_bar
    ), "The plot type you chose is incorrect. Consider using a `errorbar` or `bar` plot instead."

    if t.type_is_errorbar:
        dim = t.errorbar_dimensionality
        assert dim == (
            4,
        ), f"Expected a dimensionality of {(4,)} found a dimensionality of {dim}. Make sure you plot the pre and post test score means for the control and intervention group."
        assert t.errorbar_data_matches(
            data, 0.02
        ), "The plotted data is not valid. Make sure you select the means for y axis."
        assert t.errorbar_yerr_matches(
            yerr, 0.02
        ), "The plotted error data is not valid. Make sure you add the std error as the y-errors to the plot."
        assert (
            not t.errorbar_labels_empty
        ), "Missing labels for the errorbar. Please add labels for the groups in the errorbar."
        labels_match, missing_label = t.errorbar_labels_match(labels)
    else:  # plot is errorbar
        dim = t.bar_dimensionality
        assert dim == (
            4,
        ), f"Expected a dimensionality of {(4,)} found a dimensionality of {dim}. Make sure you plot the pre and post test score means for the control and intervention group."
        assert t.bar_data_matches(data, 0.02), "The plotted data is not valid."
        assert t.bar_yerr_matches(yerr, 0.02), "The plotted error data is not valid."
        assert (
            not t.bar_labels_empty
        ), "Missing labels for the bar. Please add labels for the groups in the bar."
        labels_match, missing_label = t.bar_labels_match(labels)
    assert (
        labels_match
    ), f"You should give your group labels a meaningful name. Expected {missing_label} to be in one of the labels. Consider renaming the labels to a meaningful name."

    assert t.y_label != "", "You are missing a label for the y axis"

    valid_label, missing_word = t.y_label_contains(["score"])
    assert (
        valid_label
    ), f'Give the y axis label a meaningful name. It should contain "{missing_word}". The current name is "{t.x_label}"'

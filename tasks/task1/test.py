from typing import Callable

from raven import test


def teacher_test(student_solution: Callable):
    t = test.Test()

    t.setup(student_solution)

    assert (
        t.plot_exists
    ), "You have not plotted any data yet. Consider adding a plot with `plt.scatter`."

    assert (
        t.type_is_scatter
    ), "The plot type you chose is incorrect. Consider using a `scatter` plot instead."
    (x_shape, y_shape) = t.scatter_dimensionality
    assert x_shape == (
        28,
    ), f"Expected x dimensionality of {(28,)} for the control group plot instead found dimensionality of {x_shape}."
    assert y_shape == (
        28,
    ), f"Expected y dimensionality of {(28,)} for the control group plot instead found dimensionality of {y_shape}."
    # fmt: off
    pairs = [(27.0, 40.0), (31.0, 34.0), (30.0, 40.416), (20.0, 40.416), (41.0, 54.0), (39.0, 51.0), (20.0, 33.0), (27.0, 36.0), (33.0, 46.0), (22.0, 29.0), (22.0, 41.0), (29.0, 40.416), (25.0, 40.416), (41.0, 47.0), (23.0, 36.0), (17.0, 30.0), (34.0, 40.0), (23.0, 27.0), (48.0, 53.0), (19.0, 26.0), (28.0, 33.0), (38.0, 46.0), (22.0, 34.0), (34.0, 45.0), (36.0, 49.0), (33.0, 47.0), (40.0, 41.0), (39.0, 52.0)]
    # fmt: on
    assert t.scatter_data_matches(
        pairs, 0.01
    ), "The plotted data for the control group has incorrect value. Make sure you select the correct columns"
    assert (
        t.x_label_exists
    ), "You are missing a x axis label for the control group plot. Consider adding a label for the x axis."
    assert (
        t.y_label_exists
    ), "You are missing a y axis label for the control group plot. Consider adding a label for the y axis."
    assert (
        t.title_exists
    ), "You are missing a title for the control group plot. Consider adding a title to the plot."

    contains_words, missing_word = t.x_label_contains(["pre", "test", "score"])
    assert (
        contains_words
    ), f'Give the x axis label a meaningful name. It should contain "{missing_word}". The current name is "{t.x_label}"'
    contains_words, missing_word = t.y_label_contains(["post", "test", "score"])

    assert (
        contains_words
    ), f'Give the y axis label a meaningful name. It should contain "{missing_word}". The current name is "{t.y_label}"'

    contains_words, missing_word = t.title_contains(["control", "group"])
    assert (
        contains_words
    ), f'Give your plot a meaningful title. It should contain "{missing_word}". The current title is "{t.title}"'

    #
    # TESTS FOR SECOND PLOT: INTERVENTION GROUP
    #

    assert (
        t.next()
    ), "You need another plot for the intervention group. Consider adding a second plot using the `scatter` method."

    assert (
        t.type_is_scatter
    ), "The plot type you chose is incorrect. Consider using a `scatter` plot instead."
    (x_shape, y_shape) = t.scatter_dimensionality
    assert x_shape == (
        29,
    ), f"Expected x dimensionality of {(29,)} for the intervention group plot instead found dimensionality of {x_shape}."
    assert y_shape == (
        29,
    ), f"Expected y dimensionality of {(29,)} for the intervention group plot instead found dimensionality of {y_shape}."

    # fmt: off
    pairs = [(24.0, 50.0), (38.0, 62.0), (34.0, 51.0), (37.0, 50.115), (31.0, 44.0), (37.0, 57.0), (25.0, 50.0), (23.0, 37.0), (12.0, 38.0), (31.0, 56.0), (36.0, 46.0), (34.0, 48.0), (41.0, 59.0), (14.0, 37.0), (7.0, 29.0), (30.0, 54.0), (42.0, 62.0), (25.0, 44.0), (29.0, 53.0), (17.0, 40.0), (40.0, 63.0), (29.0, 46.0), (33.0, 50.115), (24.0, 50.0), (38.0, 53.0), (26.0, 48.0), (41.0, 50.115), (37.0, 65.0), (41.0, 61.0)]
    # fmt: on
    assert t.scatter_data_matches(
        pairs, 0.01
    ), "The plotted data for the intervention group has incorrect value. Make sure you select the correct columns"

    assert (
        t.x_label_exists
    ), "You are missing a x axis label for the intervention group plot. Consider adding a label for the x axis."
    assert (
        t.y_label_exists
    ), "You are missing a y axis label for the intervention group plot. Consider adding a label for the y axis."
    assert (
        t.title_exists
    ), "You are missing a title for the intervention group plot. Consider adding a title to the plot."

    contains_words, missing_word = t.x_label_contains(["pre", "test", "score"])
    assert (
        contains_words
    ), f'Give the x axis label a meaningful name. It should contain "{missing_word}". The current name is "{t.x_label}"'

    contains_words, missing_word = t.y_label_contains(["post", "test", "score"])
    assert (
        contains_words
    ), f'Give the y axis label a meaningful name. It should contain "{missing_word}". The current name is "{t.y_label}"'

    contains_words, missing_word = t.title_contains(["intervention", "group"])
    assert (
        contains_words
    ), f'Give your plot a meaningful title. It should contain "{missing_word}". The current title is "{t.title}"'

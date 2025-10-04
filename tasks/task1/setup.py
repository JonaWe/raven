from typing import Callable

import numpy as np


def setup(student_solution: Callable):
    X = np.loadtxt("sheet01_data.csv", skiprows=1, delimiter="\t")

    sd = np.std(X[:, 2], axis=0)
    mean = np.mean(X[:, 2], axis=0)

    # Remove outliers 3 standard deviations away from the mean
    outliers = np.abs(X[:, 2]) > mean + 3 * sd
    X = X[~outliers]

    mean_post_control = np.mean(
        X[X[:, 1] == 0, 3], axis=0, where=~np.isnan(X[X[:, 1] == 0, 3])
    )
    mean_post_intervention = np.mean(
        X[X[:, 1] == 1, 3], axis=0, where=~np.isnan(X[X[:, 1] == 1, 3])
    )

    X[np.where(np.logical_and(X[:, 1] == 0, np.isnan(X[:, 3])))[0], 3] = (
        mean_post_control
    )
    X[np.where(np.logical_and(X[:, 1] == 1, np.isnan(X[:, 3])))[0], 3] = (
        mean_post_intervention
    )

    control_group = X[X[:, 1] == 0]
    intervention_group = X[X[:, 1] == 1]

    return lambda: student_solution(control_group, intervention_group)

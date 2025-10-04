from typing import Callable

import numpy as np


def setup(studen_solution: Callable):
    X = np.loadtxt("sheet02_data.csv", skiprows=1, delimiter="\t")
    X = np.where(
        np.isnan(X),
        np.where(np.isnan(X[:, 4:]).all(axis=1), 0, np.nanmean(X[:, 4:], axis=1))[
            :, None
        ],
        X,
    )
    X = X / np.max(X, axis=0)

    return lambda: studen_solution(X)

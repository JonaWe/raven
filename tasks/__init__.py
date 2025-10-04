from typing import Callable


class Mistake:
    """This class represents a mistake that is in a solution"""

    def __init__(self, name: str) -> None:
        self.name = name

    def __str__(self) -> str:
        return self.name

    def matches_error_message(self, message) -> bool:
        return message == self.name


class Solution:
    """This class models a solution containing the function that executes the solution and a list of mistakes"""

    SOLUTION_FUNCTION_NAME = "student_solution"
    RUNTIME_IMPORTS = """
import raven.plot as plt
import numpy as np
"""
    ORIGINAL_IMPORTS = """
import matplotlib.pyplot as plt
import numpy as np
"""

    def __init__(self, function: str, name: str, mistakes: list[Mistake]) -> None:
        self.code_string = function
        self.mistakes = mistakes
        self.name = name
        self._task = ""
        self._group = ""
        self._task_description = ""
        self._setup_function: Callable = lambda: None
        self._teacher_test: Callable = lambda: None

    @property
    def teacher_test(self):
        return self._teacher_test

    @property
    def function(self) -> Callable:
        namespace = {}
        exec(self.RUNTIME_IMPORTS + self.code_string, namespace)
        return namespace[self.SOLUTION_FUNCTION_NAME]

    @teacher_test.setter
    def teacher_test(self, value: Callable):
        self._teacher_test = value

    @property
    def setup_function(self):
        return self._setup_function

    @setup_function.setter
    def setup_function(self, value: Callable):
        self._setup_function = value

    @property
    def code(self):
        return self.ORIGINAL_IMPORTS + self.code_string

    @property
    def task(self):
        return self._task

    @task.setter
    def task(self, value: str):
        self._task = value

    @property
    def task_description(self):
        return self._task_description

    @task_description.setter
    def task_description(self, value: str):
        self._task_description = value

    @property
    def group(self):
        return self._group

    @group.setter
    def group(self, value: str):
        self._group = value

    @property
    def full_name(self):
        return f"{self._task}: {self._group}-{self.name}"

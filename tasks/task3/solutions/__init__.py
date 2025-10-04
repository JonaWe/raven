from tasks.task3 import description, setup, test
from tasks.task3.solutions import (
    solution_ii,
)

SOLUTIONS = (
    solution_ii.SOLUTIONS
)

for solution in SOLUTIONS:
    solution.task = "Task 3"
    solution.task_description = description.TASK_DESCRIPTION
    solution.teacher_test = test.teacher_test
    solution.setup_function = setup.setup

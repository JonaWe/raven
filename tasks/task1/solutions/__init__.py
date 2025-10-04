from tasks.task1 import description, setup, test
from tasks.task1.solutions import (
    group_ii,
)

SOLUTIONS = (
    group_ii.SOLUTIONS
)

for solution in SOLUTIONS:
    solution.task = "Task 1"
    solution.task_description = description.TASK_DESCRIPTION
    solution.teacher_test = test.teacher_test
    solution.setup_function = setup.setup

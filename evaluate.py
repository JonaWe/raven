"""
This module is used to run the evaluation of the solutions to the tasks.
It is not used for the actual evaluation, but rather to run the tests and print the results.
"""
from tasks.task1 import setup, test
from tasks.task1.solutions import SOLUTIONS


def print_red(text: str, suffix: str = ""):
    print(f"\033[91m{text}\033[0m{suffix}")


def print_green(text: str, suffix: str = ""):
    print(f"\033[92m{text}\033[0m{suffix}")


def print_blue(text: str, suffix: str = ""):
    print(f"\033[94m{text}\033[0m{suffix}")


def print_yellow(text: str, suffix: str = ""):
    print(f"\033[93m{text}\033[0m{suffix}")


if __name__ == "__main__":
    failed = 0
    succeded = 0
    for solution in SOLUTIONS:
        error_msg: str | None = None
        try:
            print(f"\nStarting test for: {solution.full_name}")
            x = setup.setup(solution.function)
            test.teacher_test(x)
        except AssertionError as error:
            error_msg = str(error)
        except Exception as e:
            print_red(f"Runtime Error encountered: {str(e)}")
            error_msg = str(e)
        print(f"Detected error: {error_msg}")
        print(f"Annotated mistakes: {[str(mistake) for mistake in solution.mistakes]}")

        if error_msg is None and len(solution.mistakes) == 0:
            print_green("TEST SUCCESSFUL: no err")
            succeded += 1
        elif error_msg is not None and len(solution.mistakes) != 0:
            print_green("TEST SUCCESSFUL: error detected")
            succeded += 1
        elif error_msg is None and len(solution.mistakes) != 0:
            print_red("TEST FAILED: error was not detected")
            failed += 1
        elif error_msg is not None and len(solution.mistakes) == 0:
            print_red("TEST FAILED: error in correct solution detected")
            failed += 1
        else:
            print_red("TEST FAILED: idk what is goung on")
            failed += 1

    total_tests = failed + succeded
    acc = (succeded / total_tests) * 100
    msg = f"\n-------------------------\nTest Complete:\n{succeded} out of {total_tests} test passed.\nAccuracy: {acc:.1f}%\n-------------------------\n"

    if total_tests == succeded:
        print_green(msg)
    elif total_tests == failed:
        print_red(msg)
    else:
        print_yellow(msg)

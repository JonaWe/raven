from evaluation import Result
from tasks import Solution


def run_solutions(solutions: list[Solution]) -> list[Result]:
    results: list[Result] = []
    for solution in solutions:
        response = "Correct solution"
        try:
            s = solution.setup_function(solution.function)
            solution.teacher_test(s)
        except AssertionError as error:
            response = str(error)
        except Exception as error:
            response = f"System error: {error}"
        result = Result(
            solution.code,
            solution.task,
            response,
            "raven",
            solution.mistakes,
        )
        if response == "Correct solution" and len(solution.mistakes) == 0:
            result.correct_classification = True
        elif response != "Correct solution" and len(solution.mistakes) != 0:
            result.correct_classification = True
        else:
            result.correct_classification = False

        results.append(result)
    return results

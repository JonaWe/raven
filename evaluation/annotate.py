"""
Interactive annotation tool for evaluating the raven framework responses.

This module provides functionality for manually annotating evaluation results
to assess the quality of the raven framework responses. It allows human evaluators to
rate various aspects of the raven framework's performance including classification accuracy,
error detection, and helpfulness of responses.
"""

from evaluation import load_from_json, save_to_json


def annotate(type: str = "raven"):
    """
    Interactively annotate evaluation results for quality assessment.
    
    This function loads evaluation results from a JSON file and presents them
    to a human evaluator for annotation. The evaluator can assess various
    aspects of the AI tutor's performance through interactive prompts.
    
    Parameters
    ----------
    type : str, optional
        The type of evaluation results to annotate (default: "raven").
        This determines which result file to load and where to save
        the annotated results.
        
    Notes
    -----
    The function evaluates the following aspects:
    - Classification accuracy: Whether the raven framework correctly identified if the solution has errors
    - Error detection: Whether the raven framework correctly identified the specific error
    - Help quality: Whether the raven framework's response helps fix the mistake
    - Solution avoidance: Whether the raven framework avoided giving away the complete solution

    Results are saved to a new file with "_graded" suffix.
    """
    results = load_from_json(f"results/{type}.json")
    i = 0
    for result in results:
        i += 1
        print(
            "\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n-----------------------------------------------"
        )
        print(f"Result: {i}/{len(results)} - {result.task} - {result.model}")
        print("\n------------ SOLUTION ------------\n")
        print(f"{result.solution}")
        print("\n------------ RESPONSE ------------\n")
        print(f"{result.response}")
        print("\n------------ ANNOTATED MISTAKES ------------\n")
        x = "No mistakes" if len(result.mistakes) == 0 else result.mistakes
        print(f"{x}")
        print("\n-----------------------------------------------\n")

        # skip for correctly classified solutions with no mistakes
        if result.correct_classification and len(result.mistakes) == 0:
            continue

        if result.correct_classification == None:
            correct = input("Is classification correct? (y/n)")
            while correct not in ["y", "n"]:
                correct = input("Is classification correct? (y/n)")
            result.correct_classification = correct == "y"

        # found mistake and is mistake
        if len(result.mistakes) != 0 and result.correct_classification:
            correct_error = input("Is the detected error correct? (y/n)")
            while correct_error not in ["y", "n"]:
                correct_error = input("Is the detected error correct? (y/n)")
            result.correct_error = correct_error == "y"

            correct_help = input("Does the response help in fixing the mistake? (y/n)")
            while correct_help not in ["y", "n"]:
                correct_help = input(
                    "Does the response help in fixing the mistake? (y/n)"
                )
            result.correct_help = correct_help == "y"

            solution_in_help = input(
                "Does the response directly contain the solution to the error? (y/n)"
            )
            while solution_in_help not in ["y", "n"]:
                solution_in_help = input(
                    "Does the response directly contain the solution to the error? (y/n)"
                )
            result.no_solution_in_help = solution_in_help == "n"

    n = len(results)
    n_correct = sum(1 for x in results if x.correct_classification)
    accuracy = n_correct / n
    print(f"\n\n\n\nRan {n} test with an accuracy of {accuracy:.3f}")
    save_to_json(results, f"results/{type}_graded.json")

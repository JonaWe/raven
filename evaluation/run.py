"""
This module is used to run the the solutions for the raven framework and the baseline model.
The results method is only used for debugging. The acutual evaluation is done in the evaluate.ipynb notebook.
"""
import numpy as np

from evaluation import baseline, raven, load_from_json, save_to_json
from tasks import task1, task2, task3


def print_red(text: str, suffix: str = ""):
    print(f"\033[91m{text}\033[0m{suffix}")


def print_green(text: str, suffix: str = ""):
    print(f"\033[92m{text}\033[0m{suffix}")


def print_blue(text: str, suffix: str = ""):
    print(f"\033[94m{text}\033[0m{suffix}")


def print_yellow(text: str, suffix: str = ""):
    print(f"\033[93m{text}\033[0m{suffix}")


def run(type: str = "raven"):
    all_solutions = task1.SOLUTIONS + task2.SOLUTIONS + task3.SOLUTIONS
    if type == "raven":
        results = raven.run_solutions(all_solutions)
    else:
        results = baseline.run_solutions(all_solutions)

    for result in results:
        print("\n-----------------------------------------------")
        print(f"{result.task} - {result.model}")
        print("\n--- RESPONSE + MISTAKES ---\n")
        print(f"{result.response}")
        print(f"{result.mistakes}")
        print(f"Correctly classified: {result.correct_classification}")
        print("\n-----------------------------------------------\n")

    n = len(results)
    n_correct = sum(1 for x in results if x.correct_classification)

    accuracy = n_correct / n
    print(f"Ran {n} test with an accuracy of {accuracy:.3f}")

    save_to_json(results, f"results/{type}.json")


def results():
    raven_file = "results/raven_graded.json"
    raven_results = load_from_json(raven_file)

    # Identify correct and incorrect solutions
    correct_results = [result for result in raven_results if len(result.mistakes) == 0]
    incorrect_results = [result for result in raven_results if len(result.mistakes) > 0]

    # Identify correct and incorrect solutions globally
    correct_results = [result for result in raven_results if len(result.mistakes) == 0]
    incorrect_results = [result for result in raven_results if len(result.mistakes) > 0]

    def calculate_statistics(results_subset):
        correct_classifications = np.array(
            [
                result.correct_classification
                for result in results_subset
                if result.correct_classification is not None
            ]
        )
        correct_errors = np.array(
            [
                result.correct_error
                for result in results_subset
                if result.correct_error is not None
            ]
        )
        correct_helps = np.array(
            [
                result.correct_help
                for result in results_subset
                if result.correct_help is not None
            ]
        )
        no_solution_in_helps = np.array(
            [
                result.no_solution_in_help
                for result in results_subset
                if result.no_solution_in_help is not None
            ]
        )

        classification_accuracy = (
            np.mean(correct_classifications)
            if correct_classifications.size > 0
            else None
        )
        error_accuracy = np.mean(correct_errors) if correct_errors.size > 0 else None
        help_accuracy = np.mean(correct_helps) if correct_helps.size > 0 else None
        no_solution_rate = (
            np.mean(no_solution_in_helps) if no_solution_in_helps.size > 0 else None
        )

        return {
            "classification_accuracy": classification_accuracy,
            "error_accuracy": error_accuracy,
            "help_accuracy": help_accuracy,
            "no_solution_rate": no_solution_rate,
            "count": len(results_subset),
        }

    def print_stats(title, stats, total=None):
        print(f"=== {title} ===")
        if total is not None:
            print(f"Count: {stats['count']} ({stats['count'] / total:.2%})")
        else:
            print(f"Count: {stats['count']}")

        if stats["classification_accuracy"] is not None:
            print(f"Classification Accuracy: {stats['classification_accuracy']:.2%}")
        else:
            print("Classification Accuracy: N/A")

        if stats["error_accuracy"] is not None:
            print(f"Error Identification Accuracy: {stats['error_accuracy']:.2%}")
        else:
            print("Error Identification Accuracy: N/A")

        if stats["help_accuracy"] is not None:
            print(f"Help Quality Accuracy: {stats['help_accuracy']:.2%}")
        else:
            print("Help Quality Accuracy: N/A")

        if stats["no_solution_rate"] is not None:
            print(f"Rate of No Solution in Help: {stats['no_solution_rate']:.2%}")
        else:
            print("Rate of No Solution in Help: N/A")
        print()

    # TODO: calculate precision and recall for results

    total_count = len(raven_results)
    all_stats = calculate_statistics(raven_results)
    correct_stats = calculate_statistics(correct_results)
    incorrect_stats = calculate_statistics(incorrect_results)

    print_stats("All Results (General Dataset)", all_stats)
    print_stats("Correct Solutions", correct_stats, total=total_count)
    print_stats("Incorrect Solutions", incorrect_stats, total=total_count)

    # print("\n\n================ PER TASK STATISTICS ================\n")
    #
    # task_results = defaultdict(list)
    # for result in raven_results:
    #     task_results[result.full_solution_name].append(result)
    #
    # for task_name, task_result_list in task_results.items():
    #     total_task_count = len(task_result_list)
    #     task_correct = [r for r in task_result_list if len(r.mistakes) == 0]
    #     task_incorrect = [r for r in task_result_list if len(r.mistakes) > 0]
    #
    #     task_all_stats = calculate_statistics(task_result_list)
    #     task_correct_stats = calculate_statistics(task_correct)
    #     task_incorrect_stats = calculate_statistics(task_incorrect)
    #
    #     print(f"######### Task: {task_name} #########\n")
    #     print_stats("All Task Results", task_all_stats)
    #     print_stats(
    #         "Correct Solutions in Task", task_correct_stats, total=total_task_count
    #     )
    #     print_stats(
    #         "Incorrect Solutions in Task", task_incorrect_stats, total=total_task_count
    #     )
    #     print("-------------------------------------------------------\n")

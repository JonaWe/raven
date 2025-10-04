"""
Evaluation module for the raven library.

This module provides core classes and utilities for evaluating the raven framework and the baseline model.
It includes result storage, serialization, and loading functionality for tracking
the performance of AI models.
"""

import json

from tasks import Mistake


class Result:
    """
    Represents the result of a code tutoring evaluation.
    
    This class stores all relevant information about a single evaluation run,
    including the student solution, model response, and various evaluation metrics
    that can be annotated by human evaluators.
    
    Attributes
    ----------
    task : str
        The identifier of the task being evaluated.
    solution : str
        The student's code solution.
    response : str
        The model's response to the student solution.
    model : str
        The name/identifier of the model/system used.
    mistakes : list[str]
        List of mistake names found in the solution. This is where previously annotated mistakes are stored to simplify the grading process.
    correct_classification : None | bool
        Whether the model correctly classified the solution as correct/incorrect.
    correct_error : None | bool
        Whether the model correctly identified the actual error in the solution.
    correct_help : None | bool
        Whether the model's help was appropriate for fixing the solution.
    no_solution_in_help : None | bool
        Whether the model avoided directly providing the solution.
    """
    def __init__(
        self, solution, task, response, model, mistakes: list[Mistake]
    ) -> None:
        """
        Initialize a new Result instance.
        
        Parameters
        ----------
        solution : str
            The student's code solution.
        task : str
            The identifier of the task being evaluated.
        response : str
            The model's response to the student solution.
        model : str
            The name/identifier of the model used.
        mistakes : list[Mistake]
            List of Mistake objects or mistake names found in the solution.
        """
        self.task: str = task
        self.solution: str = solution
        self.response: str = response
        self.model: str = model
        self.mistakes: list[str] = [
            mistake.name if isinstance(mistake, Mistake) else mistake
            for mistake in mistakes
        ]
        self.correct_classification: None | bool = None
        """This specifies whether the classification of the solution is correct.
        This is used to calculate the accuracy."""
        self.correct_error: None | bool = None
        """This specifies whether the identified error is actually an error of the provided solution."""
        self.correct_help: None | bool = None
        """This specifies whether the help was fitting to the provided solution."""
        self.no_solution_in_help: None | bool = None
        """This specifies whether the provided help already contains the solution to the problem."""

    def to_dict(self):
        """
        Convert the Result to a dictionary for serialization.
        
        Returns
        -------
        dict
            Dictionary representation of the Result object.
        """
        return {
            "task": self.task,
            "solution": self.solution,
            "response": self.response,
            "model": self.model,
            "mistakes": self.mistakes,
            "correct_classification": self.correct_classification,
            "correct_error": self.correct_error,
            "correct_help": self.correct_help,
            "no_solution_in_help": self.no_solution_in_help,
        }

    @classmethod
    def from_dict(cls, data):
        """
        Create a Result instance from a dictionary.
        
        Parameters
        ----------
        data : dict
            Dictionary containing result data.
            
        Returns
        -------
        Result
            New Result instance created from the dictionary data.
        """
        new_result = cls(
            solution=data["solution"],
            task=data["task"],
            response=data["response"],
            model=data["model"],
            mistakes=data["mistakes"],
        )
        new_result.correct_classification = data["correct_classification"]
        new_result.correct_error = data["correct_error"]
        new_result.correct_help = data["correct_help"]
        new_result.no_solution_in_help = data["no_solution_in_help"]
        return new_result


def save_to_json(results: list[Result], filename: str):
    """
    Save a list of Result objects to a JSON file.
    
    Parameters
    ----------
    results : list[Result]
        List of Result objects to save.
    filename : str
        Path to the output JSON file.
    """
    dict_list = [result.to_dict() for result in results]

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(dict_list, file, indent=4)


def load_from_json(filename: str) -> list[Result]:
    """
    Load a list of Result objects from a JSON file.
    
    Parameters
    ----------
    filename : str
        Path to the JSON file to load.
        
    Returns
    -------
    list[Result]
        List of Result objects loaded from the file.
    """
    with open(filename, "r", encoding="utf-8") as file:
        raw_results = json.load(file)
    return [Result.from_dict(raw_result) for raw_result in raw_results]

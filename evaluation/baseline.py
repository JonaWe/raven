"""
Baseline evaluation using OpenAI GPT models for code tutoring.

This module implements a baseline approach for evaluating code tutoring
using OpenAI's GPT models. It provides a wrapper around the OpenAI API
and functions to run evaluations on student solutions.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

from evaluation import Result
from tasks import Solution


class MyOpenAI:
    """
    Wrapper class for OpenAI API with predefined prompts and model configuration.
    
    This class encapsulates the OpenAI client with specific system prompts
    and model settings optimized for code tutoring tasks. It provides a
    simplified interface for generating tutoring responses.
    
    Attributes
    ----------
    SYSTEM_PROMPT : str
        The system prompt that defines the AI's role and behavior as a code tutor.
    MODEL : str
        The OpenAI model identifier used for generating responses.
    client : OpenAI
        The OpenAI client instance for API communication.
    """

    SYSTEM_PROMPT = """
You are a coding tutor.
You are provided a task and the answer of the student to the task.
Your task is to help student to get to a solution to the provided problem.
You should not provide the students with solutions.
Instead you should give them one hints about a single mistake so they can find the solution by themself.
Only provide them with one hint at a time.
You have to give them the most important hint first.
If the student solution already fulfills the criteria specified by the task you should only and exactly say "correct solution".
Your communication style is very clear, informative, direct and short.
"""
    """This is the system prompt used for all requests"""

    MODEL = "gpt-4o"
    """This is the model that is used for the responses"""

    def __init__(self) -> None:
        """
        Initialize the OpenAI wrapper.
        
        Loads the API key from environment variables (.env file) and creates
        an OpenAI client instance for API communication.
        
        Raises
        ------
        Exception
            If the OPENAI_API_KEY environment variable is not set or invalid.
        """
        # load the api key from the .env file
        load_dotenv()
        self.client = OpenAI(
            api_key=os.environ.get("OPENAI_API_KEY"),
        )

    def get_response(self, prompt: str) -> str:
        """
        Get a response from the OpenAI model using the configured system prompt.
        
        This method sends a user prompt to the OpenAI API along with the
        predefined system prompt that defines the tutoring behavior.
        
        Parameters
        ----------
        prompt : str
            The user prompt containing the task and student solution.
            
        Returns
        -------
        str
            The AI model's response containing tutoring guidance.
            
        Raises
        ------
        Exception
            If the API call fails or returns an error.
        """
        response = self.client.responses.create(
            model=self.MODEL,
            instructions=self.SYSTEM_PROMPT,
            input=prompt,
        )
        return response.output_text

    def tutor(self, task, code) -> str:
        """
        Generate tutoring feedback for a student's code solution.
        
        This method creates a formatted prompt containing the programming task
        and the student's solution, then sends it to the AI model for tutoring
        feedback.
        
        Parameters
        ----------
        task : str
            The description of the programming task or assignment.
        code : str
            The student's code solution that needs to be evaluated.
            
        Returns
        -------
        str
            The AI tutor's feedback, which may include:
            - "correct solution" if the code is correct
            - Specific hints about errors or improvements needed
            - Guidance on debugging or fixing issues
        """
        prompt = f"""
Given the following task:
{task}


The student wrote the following answer:
{code}
"""
        return self.get_response(prompt)


def run_solutions(solutions: list[Solution]) -> list[Result]:
    """
    Run baseline evaluation on a list of student solutions using OpenAI GPT.
    
    This function processes each solution through the OpenAI-based tutoring
    system and collects the results for evaluation. It serves as the main
    entry point for running baseline evaluations against the custom raven framework.

    Parameters
    ----------
    solutions : list[Solution]
        List of Solution objects containing student code, task descriptions,
        and annotated mistakes for evaluation.
        
    Returns
    -------
    list[Result]
        List of Result objects containing:
        - The original student solution
        - The AI tutor's response
        - The model identifier ("gpt-4o")
        - The annotated mistakes for comparison
        
    Notes
    -----
    This function provides progress feedback by printing the current solution
    number being processed. Each solution is processed independently, and
    any errors during individual solution processing will not affect others.
    """
    moai = MyOpenAI()
    results: list[Result] = []
    
    print(f"Running {len(solutions)} solutions")
    for solution in solutions:
        print(f"Solution {len(results) + 1}/{len(solutions)}")
        
        response = moai.tutor(solution.task_description, solution.code)
        
        result = Result(
            solution.code, solution.task, response, "gpt-4o", solution.mistakes
        )
        results.append(result)
    return results

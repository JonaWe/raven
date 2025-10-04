# RAVEN

A bachelor thesis project implementing the developed RAVEN framework for automated feedback generation for visualization exercised, with comparative evaluation against a LLM (GPT-4o) baseline.

## Overview

This project develops and evaluates an automated system for providing educational feedback on student programming solutions. The system compares two approaches:

1. **RAVEN System**: An automated testing framework that uses teacher test cases together with
2. **Baseline System**: OpenAI GPT-4o based tutoring with custom prompts

## Project Structure

```
raven/
├── evaluate.py            # Test runner used internally for debugging with more output
├── run.py                 # Main entry point for evaluations
├── .env                   # OpenAI API key
│
├── raven/                 # RAVEN plotting and testing framework
│   ├── plot.py            # Matplotlib wrapper with call tracking
│   ├── parser.py          # Call tree parser for matplotlib
│   └── test.py            # Testing framework for plot validation
│
├── tasks/                 # Programming tasks and solutions
│   └── .../               # Individual tasks
│
├── evaluation/            # Evaluation framework
│   ├── __init__.py        # Result storage and serialization
│   ├── annotate.py        # Interactive annotation tool
│   ├── baseline.py        # Run the ChatGPT baseline evaluation
│   ├── evaluate.ipynb     # Python Notebook used for the calculations for the thesis results
│   ├── raven.py           # Run the raven evaluation
│   └── run.py             # Evaluation runners and analysis
│
└── results/               # Evaluation results stored as jsons
    └── ....json           # All the results
```

## Installation

### Using Nix

```bash
# Enter the development environment
nix develop
```

### Manual Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Create a `.env` file with your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

### Running Evaluations

```bash
# Run RAVEN system evaluation
python run.py eval raven

# Run baseline system evaluation
python run.py eval baseline
```

### Manual Annotation

```bash
# Annotate RAVEN results
python run.py annotate raven

# Annotate baseline results
python run.py annotate baseline
```

### Testing Solutions

```bash
# Test all solutions for validation
python evaluate.py
```

### Analysis

```bash
# View basic result summary
python run.py results
```

**Note:** The actual results for the thesis are calculated in `evaluation/evaluate.ipynb`.

## Development

### Adding new tasks

1. Create a new task directory: tasks/task_name/
2. Implement the required modules:
    - __init__.py: task metadata and solution imports
    - solutions/: student solutions with annotations
    - test.py: teacher test functions
    - setup.py: solution setup and initialization

3. Add solutions to the task registry in `tasks/__init__.py`

### Extending the Raven System

The RAVEN framework can be extended by:

1. **Adding new plot types** in `raven/parser.py`
2. **Extending test capabilities** in `raven/test.py`

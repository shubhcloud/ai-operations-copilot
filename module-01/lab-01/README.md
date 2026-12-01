
# Lab 1: Your First LLM API Call

## Objective

Send a prompt to an LLM using Python and NVIDIA NIM.

## Requirements

- Python 3.11+
- NVIDIA NIM API key
- Internet connection

## Setup

From the repository root:

1. Create and activate the virtual environment.
2. Install the project:

   python -m pip install -e .

3. Copy `.env.nvidia` to `.env`.
4. Add your NVIDIA API key to `.env`.

## Run

From the repository root:

   python module-01-llm-fundamentals/lab-01-first-llm-api-call/main.py

## Expected Result

The program displays:

- The AI-generated response
- Input token count
- Output token count
- Total token count

## Learning Outcome

Understand how Python communicates with an LLM
through an API and receives the generated response.

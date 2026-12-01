
# Lab 02 - Tokenization and Token Usage

## Objective

Understand how LLMs consume tokens and how prompt
length affects input and total token usage.

## Prerequisites

- Python installed
- NVIDIA API key configured in the root .env
- Lab 01 setup completed
- Existing virtual environment activated

## Files

- main.py - Runs the token usage experiment

## Steps

1. Open the repository in VS Code.
2. Activate the existing virtual environment.
3. Verify the NVIDIA API configuration.
4. Run the Python program.
5. Compare input, output, and total tokens.

## Run the Lab

From the repository root:

```powershell
python .\module-01-llm-fundamentals\lab-02-tokenization\main.py
```

## Expected Result

The program runs three different prompts and displays:

- LLM response
- Input token count
- Output token count
- Total token count

## Key Learnings

1. LLMs process text as tokens.
2. Token count is not the same as word count.
3. Longer prompts generally consume more input tokens.
4. Generated output contributes to total token usage.
5. Token usage can affect application costs and context limits.

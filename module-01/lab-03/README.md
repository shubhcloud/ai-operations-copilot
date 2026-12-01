
# Lab 03 - LLM Generation Settings

## Objective

Understand how different prompts and generation settings
affect the responses produced by an LLM.

## Topics Covered

- Temperature
- Maximum output tokens
- Prompt instructions
- Comparing LLM responses

## Prerequisites

- Python installed
- Existing virtual environment activated
- NVIDIA API key configured in the root .env file
- Shared LLM client available

## Experiments

### Experiment 1 - Temperature

Send the same prompt with different temperatures:

- 0.0 - Low randomness
- 0.5 - Moderate randomness
- 1.0 - Higher randomness

Observe how the responses change.

### Experiment 2 - Maximum Tokens

Compare responses using:

- max_tokens = 60
- max_tokens = 800

Observe the differences in output length.

### Experiment 3 - Prompt Instructions

Compare a simple prompt with a structured prompt.

Observe how instructions influence the response format.

## Run the Lab

From the repository root:

```powershell
python module-01-llm-fundamentals/lab-03-generation-settings/main.py
```

## Expected Learning Outcomes

After completing this lab, learners should understand:

1. How temperature influences output randomness.
2. How max_tokens limits generation length.
3. How prompts affect the response.
4. Why different settings can generate different results.

## Note

Results may vary depending on the model and API.
A lower temperature does not guarantee factual accuracy.

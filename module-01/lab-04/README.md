# Module 01 - Lab 04: Understanding LLM Hallucinations

## Objective

Understand how Large Language Models can generate
incorrect or unsupported information and how providing
instructions and context can improve response reliability.

## Prerequisites

- Python installed
- VS Code installed
- Existing virtual environment
- NVIDIA API key configured in the root .env file
- Shared llm_client.py from previous labs

## Experiments

### Experiment 1 - Missing Information

Ask the LLM about a fictional Kubernetes incident
without providing incident evidence.

Observe whether it invents facts or admits uncertainty.

### Experiment 2 - Avoid Guessing

Ask the same question with explicit instructions
to avoid inventing information.

### Experiment 3 - Providing Context

Provide a fictional Kubernetes incident report
and instruct the LLM to use only that information.

Compare the generated answers.

## Run the Lab

From the repository root:

```powershell
python .\module-01-llm-fundamentals\lab-04-hallucinations\main.py
```

## Key Learning Outcomes

1. Understand what LLM hallucinations are.
2. Identify possible fabricated or unsupported answers.
3. Learn how instructions can reduce hallucination risk.
4. Understand grounding using supplied context.
5. Recognize the importance of validating LLM responses.

## Conclusion

Clear instructions and relevant context can improve
LLM reliability, but generated information still
requires verification.

This lab uses fictional incident data for demonstration.

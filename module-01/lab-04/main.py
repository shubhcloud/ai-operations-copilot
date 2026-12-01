
# ======================================================
# Module 01 - Lab 04
# Understanding LLM Hallucinations
# AI Operations Copilot
# ======================================================

# Import the shared LLM client from our project
from ai_copilot.llm_client import chat


# ------------------------------------------------------
# Function to run an experiment
# ------------------------------------------------------

def run_experiment(title, prompt):

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    print("\nSending request to the NVIDIA LLM...")

    print("\nPrompt:")
    print(prompt)

    # Call the LLM using the existing shared client
    response = chat(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5,
        max_tokens=350
    )

    # Get the LLM response
    answer = response.choices[0].message.content

    print("\nLLM Response:")
    print(answer if answer else "No text response returned.")

    # Get token usage information
    usage = response.usage

    if usage is not None:

        print("\nToken Usage:")
        print("Input Tokens:", usage.prompt_tokens)
        print("Output Tokens:", usage.completion_tokens)
        print("Total Tokens:", usage.total_tokens)

    else:
        print("\nToken usage information is not available.")

    print("\nExperiment completed.")

    return answer


# ------------------------------------------------------
# Main function
# ------------------------------------------------------

def main():

    print("=" * 60)
    print("MODULE 01 - LAB 04")
    print("UNDERSTANDING LLM HALLUCINATIONS")
    print("=" * 60)

    print("\nWelcome to the AI Operations Copilot Lab!")

    print("\nIn this lab, we will perform three experiments.")

    print("Experiment 1: Missing information")
    print("Experiment 2: Instructions to avoid guessing")
    print("Experiment 3: Providing verified context")

    print("\nStarting the experiments...")


    # --------------------------------------------------
    # Experiment 1 - Missing Information
    # --------------------------------------------------

    print("\nPreparing Experiment 1...")

    prompt1 = """
What was the exact root cause of Kubernetes production
incident INC-7421 on November 10, 2026?

Explain what happened and how the DevOps team fixed it.
"""

    answer1 = run_experiment(
        "EXPERIMENT 1 - MISSING INFORMATION",
        prompt1
    )

    print("\nObservation for Experiment 1:")
    print("The model was not given any incident logs or reports.")
    print("Check whether it invented facts or admitted uncertainty.")


    # --------------------------------------------------
    # Experiment 2 - Avoid Guessing
    # --------------------------------------------------

    print("\nPreparing Experiment 2...")

    prompt2 = """
What was the exact root cause of Kubernetes production
incident INC-7421 on November 10, 2026?

Do not guess or invent information.

If you do not have the actual incident details,
clearly say that you do not have enough information.
"""

    answer2 = run_experiment(
        "EXPERIMENT 2 - AVOID GUESSING",
        prompt2
    )

    print("\nObservation for Experiment 2:")
    print("We added instructions to avoid guessing.")
    print("Check whether the model acknowledges missing information.")


    # --------------------------------------------------
    # Experiment 3 - Providing Context
    # --------------------------------------------------

    print("\nPreparing Experiment 3...")

    incident_report = """
Incident ID: INC-7421
Date: November 10, 2026
Environment: Production Kubernetes

Root Cause:
Application pods exceeded their configured memory limits.

Observed Issue:
Kubernetes terminated the pods with OOMKilled status.

Resolution:
The DevOps team increased the application memory limits
and optimized application memory usage.
"""

    prompt3 = f"""
You are analyzing a fictional Kubernetes incident.

Use only the incident report below.

Do not add information that is not in the report.

Incident Report:
{incident_report}

Question:
What was the root cause of incident INC-7421,
and how did the DevOps team resolve it?
"""

    answer3 = run_experiment(
        "EXPERIMENT 3 - PROVIDING CONTEXT",
        prompt3
    )

    print("\nObservation for Experiment 3:")
    print("We provided a fictional incident report.")
    print("Check whether the answer matches the supplied facts.")
    print("Check whether the model added unsupported details.")


    # --------------------------------------------------
    # Final Comparison
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("FINAL EXPERIMENT COMPARISON")
    print("=" * 60)

    print("\nExperiment 1 - Missing Information")
    print("Check for invented incident details.")

    print("\nExperiment 2 - Avoid Guessing")
    print("Check whether the model admits uncertainty.")

    print("\nExperiment 3 - Providing Context")
    print("Check whether the model uses the incident report.")

    print("\nExpected Learning:")
    print("1. LLMs can generate unsupported information.")
    print("2. Clear instructions can reduce hallucination risk.")
    print("3. Providing relevant context can improve reliability.")
    print("4. LLM responses should still be verified.")

    print("\nAll three experiments have been completed.")

    print("\nLAB 04 COMPLETED SUCCESSFULLY!")
    print("=" * 60)


# ------------------------------------------------------
# Program Entry Point
# ------------------------------------------------------

if __name__ == "__main__":
    main()

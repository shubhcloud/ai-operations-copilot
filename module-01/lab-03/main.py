
from ai_copilot.llm_client import chat


# --------------------------------------------------
# Function to send a prompt to the LLM
# --------------------------------------------------

def run_test(title, prompt, temperature, max_tokens):

    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    print("\nPrompt:")
    print(prompt)

    print("\nGeneration Settings:")
    print(f"Temperature : {temperature}")
    print(f"Max Tokens  : {max_tokens}")

    print("\nSending request to the LLM...")

    # Send the request to the NVIDIA LLM API
    response = chat(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temperature,
        max_tokens=max_tokens
    )

    # Get the generated response
    answer = response.choices[0].message.content

    print("\nLLM Generated Response:")
    print("-" * 65)

    if answer:
        print(answer)
    else:
        print("No text was returned by the model.")

    print("-" * 65)

    # Display token usage
    if response.usage:
        print("\nToken Usage:")
        print(f"Prompt Tokens     : {response.usage.prompt_tokens}")
        print(f"Completion Tokens : {response.usage.completion_tokens}")
        print(f"Total Tokens      : {response.usage.total_tokens}")

    print("\nExperiment completed successfully!")


# --------------------------------------------------
# Main Program
# --------------------------------------------------

def main():

    print("\n" + "=" * 65)
    print("MODULE 01 - LAB 03")
    print("UNDERSTANDING LLM GENERATION SETTINGS")
    print("=" * 65)

    print("\nLab Objective:")
    print("Understand how temperature, maximum output tokens,")
    print("and prompt instructions affect LLM responses.")

    print("\nWe will perform three experiments:")
    print("1. Temperature Comparison")
    print("2. Maximum Output Tokens Comparison")
    print("3. Prompt Instructions Comparison")


    # ==================================================
    # EXPERIMENT 1: TEMPERATURE COMPARISON
    # ==================================================

    print("\n\n" + "#" * 65)
    print("EXPERIMENT 1: TEMPERATURE COMPARISON")
    print("#" * 65)

    print("\nObjective:")
    print("Understand how temperature affects the randomness")
    print("and variation of LLM-generated responses.")

    print("\nWe will use the same prompt with three temperatures:")
    print("0.0 - Low randomness")
    print("0.5 - Moderate randomness")
    print("1.0 - Higher randomness")

    prompt = (
        "Suggest three ways to improve Kubernetes "
        "application performance."
    )

    # Test 1: Low Temperature
    run_test(
        title="EXPERIMENT 1A: LOW TEMPERATURE",
        prompt=prompt,
        temperature=0.0,
        max_tokens=500
    )

    # Test 2: Medium Temperature
    run_test(
        title="EXPERIMENT 1B: MEDIUM TEMPERATURE",
        prompt=prompt,
        temperature=0.5,
        max_tokens=500
    )

    # Test 3: High Temperature
    run_test(
        title="EXPERIMENT 1C: HIGH TEMPERATURE",
        prompt=prompt,
        temperature=1.0,
        max_tokens=500
    )

    print("\n" + "=" * 65)
    print("EXPERIMENT 1 - OBSERVATION")
    print("=" * 65)

    print("Compare the three responses displayed above.")
    print("Low temperature generally produces more focused responses.")
    print("Higher temperature generally increases response variation.")
    print("Different outputs are not guaranteed on every request.")


    # ==================================================
    # EXPERIMENT 2: MAXIMUM OUTPUT TOKENS
    # ==================================================

    print("\n\n" + "#" * 65)
    print("EXPERIMENT 2: MAXIMUM OUTPUT TOKENS")
    print("#" * 65)

    print("\nObjective:")
    print("Understand how max_tokens limits the number")
    print("of tokens the model can generate.")

    print("\nWe will compare two different token limits:")
    print("60  - Small generation budget")
    print("800 - Large generation budget")

    prompt = "Explain Kubernetes autoscaling with examples."

    # Test 1: Small Token Limit
    run_test(
        title="EXPERIMENT 2A: SMALL TOKEN LIMIT",
        prompt=prompt,
        temperature=0.2,
        max_tokens=60
    )

    # Test 2: Large Token Limit
    run_test(
        title="EXPERIMENT 2B: LARGE TOKEN LIMIT",
        prompt=prompt,
        temperature=0.2,
        max_tokens=800
    )

    print("\n" + "=" * 65)
    print("EXPERIMENT 2 - OBSERVATION")
    print("=" * 65)

    print("Compare the generated responses and token usage.")
    print("A smaller max_tokens value limits generation length.")
    print("A larger value allows the model to generate more tokens.")
    print("A larger limit does not force a longer response.")
    print("Some models also consume tokens for internal reasoning.")


    # ==================================================
    # EXPERIMENT 3: PROMPT INSTRUCTIONS
    # ==================================================

    print("\n\n" + "#" * 65)
    print("EXPERIMENT 3: PROMPT INSTRUCTIONS")
    print("#" * 65)

    print("\nObjective:")
    print("Understand how changing prompt instructions")
    print("affects the format and structure of LLM responses.")

    print("\nWe will compare:")
    print("1. A simple prompt")
    print("2. A structured prompt")

    # Test 1: Simple Prompt
    run_test(
        title="EXPERIMENT 3A: SIMPLE PROMPT",
        prompt="Explain Kubernetes Pods.",
        temperature=0.2,
        max_tokens=500
    )

    # Test 2: Structured Prompt
    run_test(
        title="EXPERIMENT 3B: STRUCTURED PROMPT",
        prompt="Explain Kubernetes Pods in exactly three bullet points.",
        temperature=0.2,
        max_tokens=500
    )

    print("\n" + "=" * 65)
    print("EXPERIMENT 3 - OBSERVATION")
    print("=" * 65)

    print("Compare the format of the two generated responses.")
    print("The simple prompt allows a flexible response format.")
    print("The structured prompt requests exactly three bullet points.")
    print("Clear instructions help guide model output.")
    print("However, the model may not follow every instruction perfectly.")


    # ==================================================
    # FINAL LAB SUMMARY
    # ==================================================

    print("\n\n" + "=" * 65)
    print("LAB 03 - FINAL SUMMARY")
    print("=" * 65)

    print("\nIn this lab, we learned:")

    print("\n1. Temperature")
    print("   Controls randomness during token selection.")

    print("\n2. Maximum Output Tokens")
    print("   Limits how many tokens the LLM can generate.")

    print("\n3. Prompt Instructions")
    print("   Influence the structure and format of responses.")

    print("\nReal-World Application:")
    print("These settings help us configure the behavior")
    print("of our AI Operations Copilot.")

    print("\n" + "=" * 65)
    print("MODULE 01 - LAB 03 COMPLETED")
    print("=" * 65)


# --------------------------------------------------
# Execute the program
# --------------------------------------------------

if __name__ == "__main__":
    main()

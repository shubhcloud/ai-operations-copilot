
from ai_copilot.llm_client import chat


print("=" * 60)
print("MODULE 1 - LAB 1: FIRST LLM API CALL")
print("=" * 60)


# STEP 1: Prepare the prompt
print("\n[STEP 1] Preparing the prompt...")

prompt = "Explain Kubernetes in three simple sentences."

print("User Prompt:", prompt)


# STEP 2: Create the message
print("\n[STEP 2] Creating the message...")

messages = [
    {
        "role": "user",
        "content": prompt
    }
]

print("Message created successfully!")
print("Message:", messages)


# STEP 3: Call the LLM
print("\n[STEP 3] Calling the LLM...")

try:

    response = chat(messages)

    print("\n[STEP 4] Extracting the AI response...")

    ai_answer = response.choices[0].message.content

    print("\n" + "=" * 60)
    print("AI GENERATED RESPONSE")
    print("=" * 60)

    print(ai_answer)

    print("\n" + "=" * 60)
    print("TOKEN USAGE")
    print("=" * 60)

    # STEP 5: Display token information
    if response.usage:

        input_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens
        total_tokens = response.usage.total_tokens

        print("Input Tokens:", input_tokens)
        print("Output Tokens:", output_tokens)
        print("Total Tokens:", total_tokens)

    else:
        print("Token information was not returned by the API.")

    print("\n[STEP 6] Lab completed successfully!")

except Exception as error:

    print("\n[ERROR] Something went wrong!")
    print("Error Type:", type(error).__name__)
    print("Error Details:", error)


print("\n" + "=" * 60)
print("END OF LAB 1")
print("=" * 60)


from ai_copilot.llm_client import chat


# Step 1: Prepare the prompt
messages = [
    {
        "role": "user",
        "content": "Explain Kubernetes in three simple sentences."
    }
]


# Step 2: Send the prompt to the LLM
response = chat(messages)
print("Finish Reason:", response.choices[0].finish_reason)
print("AI Content:", response.choices[0].message.content)

# Step 3: Display the model's answer
print("\n===== AI RESPONSE =====\n")
print(response.choices[0].message.content)


# Step 4: Display token usage
print("\n===== TOKEN USAGE =====\n")

if response.usage:
    print("Input Tokens:", response.usage.prompt_tokens)
    print("Output Tokens:", response.usage.completion_tokens)
    print("Total Tokens:", response.usage.total_tokens)
else:
    print("Token usage was not provided by the API.")

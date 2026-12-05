
from ai_copilot.llm_client import chat


# Step 1: Define the assistant's instructions
system_message = {
    "role": "system",
    "content": (
        "You are a helpful AI assistant for Cloud, DevOps, and AI topics. "
        "Explain concepts in simple English. "
        "Keep answers clear and easy to understand."
    )
}

# Step 2: Create a list to store conversation messages
messages = [system_message]

# Step 3: Display the welcome message
print("==========================================")
print("       AI CONVERSATIONAL ASSISTANT")
print("==========================================")
print("Welcome to Module 2 - Lab 1")
print("Ask questions about Cloud, DevOps, or AI.")
print("Type 'exit' to close the chatbot.")
print("==========================================")

# Step 4: Start the conversation
while True:

    print("\n------------------------------------------")

    user_input = input("You: ").strip()

    # Step 5: Check whether the user wants to exit
    if user_input.lower() == "exit":
        print("\nThank you for using the AI Assistant!")
        print("Chatbot stopped successfully.")
        break

    # Step 6: Check for empty input
    if not user_input:
        print("Please enter a question.")
        continue

    # Step 7: Add the user's question to the messages
    messages.append({
        "role": "user",
        "content": user_input
    })

    print("\nSending your question to the LLM...")
    print("Generating AI response...")

    try:
        # Step 8: Call the existing NVIDIA LLM client
        response = chat(
            messages=messages,
            temperature=0.5,
            max_tokens=300
        )

        # Step 9: Extract the AI-generated response
        ai_answer = response.choices[0].message.content

        if not ai_answer:
            raise ValueError("The model returned an empty response.")

        # Step 10: Display the AI response
        print("\nAI Assistant:")
        print(ai_answer)

        # Step 11: Save the AI response in the history
        messages.append({
            "role": "assistant",
            "content": ai_answer
        })

        print("\nConversation history updated successfully.")

        # Step 12: Display token usage
        if response.usage:
            print("\nToken Usage:")
            print("Input Tokens:", response.usage.prompt_tokens)
            print("Output Tokens:", response.usage.completion_tokens)
            print("Total Tokens:", response.usage.total_tokens)

        # Step 13: Display the conversation count
        total_questions = (len(messages) - 1) // 2

        print("\nTotal Questions Asked:", total_questions)

    except Exception as error:
        print("\nAn error occurred while communicating with the LLM.")
        print("Error Details:", error)
        print("Please try again.")

        # Remove the unanswered user message
        messages.pop()

print("\nProgram execution completed.")

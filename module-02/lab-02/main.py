
from ai_copilot.llm_client import chat


# Maximum number of previous conversations to keep
MAX_HISTORY = 3


def main():

    print("=" * 60)
    print("MODULE 2 - LAB 2")
    print("CONVERSATION HISTORY AND STREAMING RESPONSES")
    print("=" * 60)

    print("\nWelcome to the AI Chat Assistant!")
    print("This assistant remembers recent conversations.")
    print("AI responses will be displayed using streaming.")
    print("Type 'history' to view the conversation history.")
    print("Type 'exit' to stop the program.")

    # Step 1: Create the initial system message
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant for Cloud, "
                "DevOps, Kubernetes, and AI topics. "
                "Explain everything in simple language."
            )
        }
    ]

    print("\n[INFO] System message created successfully.")
    print("[INFO] Maximum saved conversation rounds:", MAX_HISTORY)

    # Step 2: Start the conversation
    while True:

        print("\n" + "-" * 60)

        user_input = input("You: ").strip()

        # Exit the program
        if user_input.lower() == "exit":
            print("\n[INFO] Ending the conversation.")
            print("Thank you for using the AI Chat Assistant!")
            break

        # Ignore empty input
        if not user_input:
            print("[WARNING] Please enter a question.")
            continue

        # Display saved conversation history
        if user_input.lower() == "history":

            print("\n========== CONVERSATION HISTORY ==========")

            for message in messages:

                if message["role"] == "system":
                    continue

                print(message["role"].upper() + ":")
                print(message["content"])
                print()

            print("==========================================")
            continue

        # Step 3: Add user message to history
        messages.append({
            "role": "user",
            "content": user_input
        })

        print("\n[INFO] User question added to conversation history.")
        print("[INFO] Sending messages to NVIDIA LLM...")
        print("[INFO] Total messages sent:", len(messages))

        try:

            # Step 4: Request a streaming response
            response = chat(
                messages=messages,
                temperature=0.5,
                max_tokens=300,
                stream=True
            )

            print("\nAI: ", end="", flush=True)

            # Store the complete answer while printing chunks
            ai_response = ""

            for chunk in response:

                if not chunk.choices:
                    continue

                text = chunk.choices[0].delta.content

                if text:
                    print(text, end="", flush=True)
                    ai_response += text

            print()

            # Step 5: Save the completed AI response
            if not ai_response.strip():
                print("\n[WARNING] No text response received.")
                messages.pop()
                continue

            messages.append({
                "role": "assistant",
                "content": ai_response
            })

            print("\n[INFO] Streaming completed successfully.")
            print("[INFO] AI response saved in conversation history.")

            # Step 6: Limit saved conversation history
            if len(messages) > (1 + MAX_HISTORY * 2):

                print("[INFO] Conversation history limit reached.")
                print("[INFO] Removing older conversation messages.")

                messages = (
                    [messages[0]]
                    + messages[-MAX_HISTORY * 2:]
                )

            # Step 7: Display history information
            print("\n========== HISTORY INFORMATION ==========")
            print("Total saved messages:", len(messages))
            print("System messages: 1")
            print("Saved conversation rounds:", (len(messages) - 1) // 2)
            print("Maximum conversation rounds:", MAX_HISTORY)
            print("=========================================")

        except Exception as error:

            print("\n[ERROR] Unable to get response from the AI.")
            print("[ERROR] Details:", error)

            # Remove the unanswered user question
            messages.pop()

            print("[INFO] Unanswered question removed from history.")
            print("[INFO] You can try asking another question.")

    print("\n" + "=" * 60)
    print("LAB 2 COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()

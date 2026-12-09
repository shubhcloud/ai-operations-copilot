
import json
import csv
import time
from ai_copilot.llm_client import chat


# ==========================================
# STEP 1: LAB CONFIGURATION
# ==========================================

print("\n==========================================")
print("MODULE 2 - LAB 3")
print("AI IT SUPPORT TICKET CLASSIFIER")
print("==========================================")

# Start with 2 tickets for testing.
# Change this value to 20 for the full lab.
TICKETS_TO_TEST = 20

temperatures = [0, 0.7]

prompt_types = [
    "basic",
    "definitions",
    "few_shot"
]


# ==========================================
# STEP 2: PREPARE IT SUPPORT TICKETS
# ==========================================

tickets = [
    {
        "id": 1,
        "text": "My laptop cannot connect to office Wi-Fi.",
        "expected": "network"
    },
    {
        "id": 2,
        "text": "I forgot my company account password.",
        "expected": "account_access"
    },
    {
        "id": 3,
        "text": "The VPN disconnects every ten minutes.",
        "expected": "network"
    },
    {
        "id": 4,
        "text": "The office internet connection is very slow.",
        "expected": "network"
    },
    {
        "id": 5,
        "text": "I cannot access an internal website because DNS lookup fails.",
        "expected": "network"
    },
    {
        "id": 6,
        "text": "The office network cable is connected but there is no connectivity.",
        "expected": "network"
    },
    {
        "id": 7,
        "text": "My laptop keyboard has stopped working.",
        "expected": "hardware"
    },
    {
        "id": 8,
        "text": "My laptop screen is completely black.",
        "expected": "hardware"
    },
    {
        "id": 9,
        "text": "The office printer is not powering on.",
        "expected": "hardware"
    },
    {
        "id": 10,
        "text": "My laptop battery is not charging.",
        "expected": "hardware"
    },
    {
        "id": 11,
        "text": "My external monitor is flickering.",
        "expected": "hardware"
    },
    {
        "id": 12,
        "text": "Microsoft Teams crashes whenever I open it.",
        "expected": "software"
    },
    {
        "id": 13,
        "text": "Microsoft Excel freezes when opening spreadsheets.",
        "expected": "software"
    },
    {
        "id": 14,
        "text": "An application fails to install on Windows.",
        "expected": "software"
    },
    {
        "id": 15,
        "text": "The latest Windows update keeps failing.",
        "expected": "software"
    },
    {
        "id": 16,
        "text": "Visual Studio Code closes unexpectedly.",
        "expected": "software"
    },
    {
        "id": 17,
        "text": "My account is locked after multiple login attempts.",
        "expected": "account_access"
    },
    {
        "id": 18,
        "text": "I cannot access a folder due to insufficient permissions.",
        "expected": "account_access"
    },
    {
        "id": 19,
        "text": "My multi-factor authentication code is not working.",
        "expected": "account_access"
    },
    {
        "id": 20,
        "text": "I need permission to access the company dashboard.",
        "expected": "account_access"
    }
]

print("\nSTEP 2: Ticket dataset loaded.")
print("Total available tickets:", len(tickets))
print("Tickets selected for this run:", TICKETS_TO_TEST)


# ==========================================
# STEP 3: CREATE PROMPTS
# ==========================================

def create_prompt(ticket_text, prompt_type):

    # Basic prompt
    if prompt_type == "basic":

        instruction = """
Classify the following IT support ticket.

Allowed categories:
network, hardware, software, account_access

Return only a valid JSON object with:
category, priority, summary, suggested_next_steps

Use low, medium, or high for priority.
"""

    # Prompt with category definitions
    elif prompt_type == "definitions":

        instruction = """
You are an IT support ticket classifier.

Classify tickets using these category definitions:

network: Internet, Wi-Fi, VPN, DNS, connectivity.
hardware: Laptop, keyboard, monitor, physical devices.
software: Applications, installation, updates, operating systems.
account_access: Login, passwords, MFA, user permissions.

Return only a valid JSON object with:
category, priority, summary, suggested_next_steps

Use low, medium, or high for priority.
"""

    # Few-shot prompt
    else:

        instruction = """
You are an IT support ticket classifier.

Allowed categories:
network, hardware, software, account_access

Example 1:
Ticket: My laptop cannot connect to Wi-Fi.
Category: network

Example 2:
Ticket: I forgot my account password.
Category: account_access

Return only a valid JSON object with:
category, priority, summary, suggested_next_steps

Use low, medium, or high for priority.
"""

    prompt = instruction + "\nTicket: " + ticket_text

    return prompt


print("\nSTEP 3: All three prompting techniques are ready.")


# ==========================================
# STEP 4: CLASSIFY A TICKET
# ==========================================

def classify_ticket(ticket_text, prompt_type, temperature):

    prompt = create_prompt(ticket_text, prompt_type)

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = chat(
        messages=messages,
        temperature=temperature,
        max_tokens=250
    )

    answer = response.choices[0].message.content.strip()

    # Some models return JSON inside markdown fences.
    if answer.startswith("```"):

        lines = answer.splitlines()

        if lines[0].startswith("```"):
            lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        answer = "\n".join(lines).strip()

    # Convert JSON text into a Python dictionary.
    result = json.loads(answer)

    return result


print("\nSTEP 4: Ticket classification function is ready.")


# ==========================================
# STEP 5: RUN THE EXPERIMENT
# ==========================================

all_results = []

print("\nSTEP 5: Starting ticket classification.")

for prompt_type in prompt_types:

    for temperature in temperatures:

        print("\n==========================================")
        print("PROMPT TYPE:", prompt_type)
        print("TEMPERATURE:", temperature)
        print("==========================================")

        for ticket in tickets[:TICKETS_TO_TEST]:

            print("\n------------------------------------------")
            print("Ticket ID:", ticket["id"])
            print("Ticket:", ticket["text"])
            print("Expected category:", ticket["expected"])

            try:

                result = classify_ticket(
                    ticket["text"],
                    prompt_type,
                    temperature
                )

                category = result.get("category", "")
                priority = result.get("priority", "")
                summary = result.get("summary", "")
                next_steps = result.get("suggested_next_steps", "")

                # Normalize category for comparison.
                category = str(category).strip().lower()

                if category == ticket["expected"]:
                    correct = 1
                    print("Classification Result: CORRECT")
                else:
                    correct = 0
                    print("Classification Result: INCORRECT")

                print("\nAI GENERATED OUTPUT:")
                print("Category:", category)
                print("Priority:", priority)
                print("Summary:", summary)
                print("Suggested Next Steps:", next_steps)

                print("\nCOMPLETE JSON RESPONSE:")
                print(json.dumps(result, indent=4))

            except Exception as error:

                print("\nERROR: Ticket classification failed.")
                print("Error details:", error)

                category = "error"
                priority = ""
                summary = ""
                next_steps = ""
                correct = 0

            # Save the result for evaluation.
            all_results.append({
                "ticket_id": ticket["id"],
                "ticket": ticket["text"],
                "prompt_type": prompt_type,
                "temperature": temperature,
                "expected_category": ticket["expected"],
                "predicted_category": category,
                "priority": priority,
                "summary": summary,
                "suggested_next_steps": next_steps,
                "correct": correct
            })

            print("\nWaiting 2 seconds before next API request...")
            time.sleep(2)


# ==========================================
# STEP 6: EVALUATE CLASSIFICATION ACCURACY
# ==========================================

print("\n==========================================")
print("STEP 6: CLASSIFICATION ACCURACY REPORT")
print("==========================================")

for prompt_type in prompt_types:

    for temperature in temperatures:

        total = 0
        correct_count = 0
        error_count = 0

        for item in all_results:

            if (
                item["prompt_type"] == prompt_type
                and item["temperature"] == temperature
            ):

                total += 1
                correct_count += item["correct"]

                if item["predicted_category"] == "error":
                    error_count += 1

        if total > 0:
            accuracy = (correct_count / total) * 100
        else:
            accuracy = 0

        print("\nPrompt:", prompt_type)
        print("Temperature:", temperature)
        print("Total Tickets:", total)
        print("Correct Predictions:", correct_count)
        print("Failed Requests:", error_count)
        print("Accuracy:", round(accuracy, 2), "%")


# ==========================================
# STEP 7: SAVE RESULTS TO CSV
# ==========================================

print("\n==========================================")
print("STEP 7: SAVING CLASSIFICATION RESULTS")
print("==========================================")

output_file = "module-02/lab-03/results.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "ticket_id",
        "ticket",
        "prompt_type",
        "temperature",
        "expected_category",
        "predicted_category",
        "priority",
        "summary",
        "suggested_next_steps",
        "correct"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(all_results)

print("CSV file created successfully.")
print("File location:", output_file)
print("Total result records:", len(all_results))


# ==========================================
# STEP 8: LAB COMPLETION
# ==========================================

print("\n==========================================")
print("MODULE 2 - LAB 3 COMPLETED")
print("==========================================")

print("Total Tickets Available:", len(tickets))
print("Tickets Tested Per Configuration:", TICKETS_TO_TEST)
print("Prompt Techniques Tested:", len(prompt_types))
print("Temperature Values Tested:", len(temperatures))
print("Total Classification Attempts:", len(all_results))

print("\nTopics Covered:")
print("1. IT Support Ticket Classification")
print("2. Structured JSON Responses")
print("3. Basic Prompting")
print("4. Category Definitions")
print("5. Few-Shot Prompting")
print("6. Temperature Comparison")
print("7. Classification Accuracy")
print("8. CSV Result Generation")

print("\nThank you! Lab 3 is complete.")

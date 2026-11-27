"""Experiment 11: Role-based, zero-shot, one-shot and few-shot prompting."""
import pandas as pd

rows = [
    ["T101", "Sentiment analyst", "Classify review sentiment", "The delivery was quick and the product works perfectly.", "Zero-Shot", "", ""],
    ["T102", "Customer feedback analyst", "Classify review sentiment", "The battery stopped working after one day.", "One-Shot", "The service was excellent and helpful.", "Positive"],
    ["T103", "Product review analyst", "Classify review sentiment", "The camera quality is poor and the screen is dull.", "Few-Shot", "", ""],
    ["T104", "Academic writing tutor", "Rewrite the sentence professionally", "hey, send me the project file now", "Role-Based", "", ""],
    ["T105", "Support analyst", "Classify ticket priority", "The application is unavailable for every user.", "Few-Shot", "", ""],
]
df = pd.DataFrame(rows, columns=["Example_ID", "Role", "Task", "Input_Text", "Technique", "Example_Input", "Example_Output"])
positive_words = {"quick", "perfectly", "excellent", "helpful", "love", "early", "great"}
negative_words = {"poor", "dull", "stopped", "broken", "slow", "unavailable"}

def sentiment_demo(sentence):
    words = set(sentence.lower().replace(".", "").replace(",", "").split())
    score = len(words & positive_words) - len(words & negative_words)
    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"

def construct_prompt(row):
    role, task, text, technique = row["Role"], row["Task"], row["Input_Text"], row["Technique"]
    if technique == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"
    if technique == "One-Shot":
        return f"You are a {role}. {task}. Example: {row['Example_Input']} -> {row['Example_Output']}. New input: {text}"
    if technique == "Few-Shot":
        return f"You are a {role}. {task}. Examples: Excellent service -> Positive; Poor quality -> Negative. New input: {text}"
    return f"Act as a {role}. {task}: {text}"

print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")
for _, row in df.iterrows():
    prompt = construct_prompt(row)
    if "sentiment" in row["Task"].lower():
        response = sentiment_demo(row["Input_Text"])
    elif "priority" in row["Task"].lower():
        response = "High" if "unavailable" in row["Input_Text"].lower() else "Low"
    else:
        response = "Suggested rewrite: Please share the project file at your earliest convenience."
    print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")
    print("Constructed prompt:", prompt)
    print("Python demonstration response:", response)
print("\nDemonstration completed. Responses use predefined Python rules, not a live LLM.")

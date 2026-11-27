"""Experiment 10: Rule-based prompt design evaluation (not a live LLM)."""
import pandas as pd

data = [
    ["P101", "Explain photosynthesis", "Explain this", "Act as a science tutor for a student. Explain photosynthesis in five bullet points and include an example."],
    ["P102", "Write a formal email", "You are an office assistant. Draft a formal email to a manager requesting a project meeting under 100 words in a clear subject and bullet points."],
    ["P103", "Python debugging", "Fix this code", "Act as a Python tutor. Review this code, explain the bug in three bullet points and show an example."],
    ["P104", "Summarize a report", "Summarize this", "You are a research assistant for a college report. Summarize the report in five bullet points and add a table."],
    ["P105", "Compare algorithms", "Do this", "Act as an algorithms tutor. Compare these algorithms in a table with one example for each."],
]
rows = []
for row in data:
    if len(row) == 3:
        rows.append([row[0], row[1], "", row[2]])
    else:
        rows.append(row)
df = pd.DataFrame(rows, columns=["Prompt_ID", "Task", "Weak_Prompt", "Improved_Prompt"])

def evaluate_prompt(prompt):
    text = prompt.lower()
    features = {
        "Role": any(word in text for word in ["act as", "you are"]),
        "Context": any(word in text for word in ["student", "manager", "college", "project", "report"]),
        "Clear task": any(word in text for word in ["explain", "draft", "review", "summarize", "compare"]),
        "Constraints": any(word in text for word in ["words", "bullet", "under", "three", "five"]),
        "Output format": any(word in text for word in ["table", "subject", "bullet points", "example"]),
    }
    return sum(features.values()), features

print("----- PROMPT DESIGN AND EVALUATION -----")
for _, row in df.iterrows():
    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])
    improved_score, features = evaluate_prompt(row["Improved_Prompt"])
    print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")
    print(f"Weak prompt score : {weak_score}/5")
    print(f"Improved prompt score : {improved_score}/5")
    print("Satisfied features :", ", ".join(k for k, v in features.items() if v))
    print("Evaluation :", "Improved" if improved_score > weak_score else "Needs review")
df["Weak_Score"] = df["Weak_Prompt"].apply(lambda x: evaluate_prompt(x)[0])
df["Improved_Score"] = df["Improved_Prompt"].apply(lambda x: evaluate_prompt(x)[0])
print("\n----- OVERALL SUMMARY -----")
print("Average weak prompt score :", round(df["Weak_Score"].mean(), 2))
print("Average improved prompt score:", round(df["Improved_Score"].mean(), 2))
print("\nEvaluation completed. This is a rule-based prompt-quality checklist, not an LLM evaluation.")

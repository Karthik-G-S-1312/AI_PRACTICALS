"""Experiment 13: Keyword-overlap study assistant using CSV-style materials."""
import pandas as pd
import re

materials = [
    ["Artificial Intelligence", "Functions", "A function is a reusable block of code that performs a task.", "function reusable code", "What is a function?", "Easy", "A reusable block of code"],
    ["Python Programming", "Lists", "A list is an ordered, mutable collection that can store multiple values.", "list ordered mutable collection", "What does mutable mean?", "Easy", "Its contents can be changed"],
    ["Artificial Intelligence", "Machine Learning", "Machine learning enables systems to learn patterns from data and improve predictions.", "machine learning data patterns", "What does machine learning learn from?", "Medium", "Data"],
    ["Artificial Intelligence", "Neural Networks", "A neural network is a computational model inspired by connected neurons. It contains layers of nodes that learn patterns through training.", "neural networks nodes layers training", "What are the basic units in a neural network commonly called?", "Medium", "Nodes or neurons"],
    ["Data Science", "Data Cleaning", "Data cleaning identifies and fixes missing, duplicate or inconsistent values before analysis.", "data cleaning missing duplicate values", "Why clean data?", "Easy", "To improve data quality"],
    ["Data Science", "Data Visualization", "Data visualization presents information through charts and plots to reveal patterns.", "visualization charts plots patterns", "Name one common visualization form.", "Easy", "A chart"],
]
df = pd.DataFrame(materials, columns=["Topic", "Concept", "Explanation", "Keywords", "Quiz_Question", "Difficulty", "Answer"])

def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))

def retrieve_material(query):
    query_words = tokenize(query)
    scores = []
    for _, row in df.iterrows():
        text = " ".join([row["Topic"], row["Concept"], row["Explanation"], row["Keywords"]])
        scores.append(len(query_words & tokenize(text)) / max(len(query_words), 1))
    best_index = scores.index(max(scores))
    return (None, 0) if scores[best_index] == 0 else (df.iloc[best_index], scores[best_index])

def study_assistant(query):
    material, score = retrieve_material(query)
    if material is None:
        print("No matching material found. Try another concept.")
        return
    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic :", material["Topic"])
    print("Concept :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")
    print("\n----- QUICK QUIZ -----")
    print("Question :", material["Quiz_Question"])
    print("Difficulty :", material["Difficulty"])
    print("Answer :", material["Answer"])

print("Available concepts:", ", ".join(df["Concept"].tolist()))
query = input("\nEnter a topic or concept to study: ")
study_assistant(query)
print("\nStudy assistant session completed.")
print("Note: Matching is based on CSV keyword overlap, not a live Generative AI model.")

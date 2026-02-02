from transformers import pipeline
from database import get_connection

# Explanation model (small & stable)
explainer = pipeline(
    "text-generation",
    model="distilgpt2"
)

# Lightweight summarization model (FAST)
summarizer = pipeline(
    "text-generation",
    model="t5-small"
)

topic = input("Enter topic or text: ")

# Explanation
explanation = explainer(
    "Explain in simple words: " + topic,
    max_length=120,
    num_return_sequences=1
)[0]["generated_text"]

# Summary
summary = summarizer(
    "summarize: " + topic,
    max_length=60,
    num_return_sequences=1
)[0]["generated_text"]

# Save to database
conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    "INSERT INTO study_logs (topic, explanation, summary) VALUES (%s, %s, %s)",
    (topic, explanation, summary)
)

conn.commit()
conn.close()

print("\n--- Explanation ---\n")
print(explanation)

print("\n--- Summary ---\n")
print(summary)

import os
from google import genai

# Get Gemini API key securely
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found.")
    exit()

# Create Gemini client
client = genai.Client(api_key=api_key)

# Welcome message
print("=" * 60)
print("                 AI STUDY ASSISTANT")
print("=" * 60)

print("\nWelcome! I can help you understand technical topics.")
print("Type 'exit' anytime to close the application.")

while True:

    question = input("\nWhat would you like to learn?\n> ")

    # Exit option
    if question.lower() == "exit":
        print("\nThank you for using AI Study Assistant!")
        print("Keep learning and keep improving. 🚀")
        break

    # Prevent empty questions
    if not question.strip():
        print("Please enter a question.")
        continue

    prompt = f"""
You are an AI Study Assistant helping a college student learn.

Student question:
{question}

Provide the response in this format:

Simple Explanation:
Explain the concept in simple, beginner-friendly language.

Key Points:
Give 3 to 5 important points.

Example:
Give one simple real-world or programming example.

Practice Question:
Give one question the student can answer to test their understanding.

Keep the response educational, clear, and concise.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        print("\n" + "=" * 60)
        print("              AI STUDY ASSISTANT")
        print("=" * 60)

        print(response.text)

    except Exception as e:
        print("\nSomething went wrong.")
        print("Error type:", type(e).__name__)
        print("Error:", e)
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

with open("faq.txt", "r", encoding="utf-8") as file:
    college_info = file.read()

print("=" * 40)
print("      College FAQ Bot")
print("=" * 40)

while True:
    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("Thank you for using the College FAQ Bot!")
        break

    prompt = f"""
You are a helpful college assistant.

Answer ONLY using the following college information.

If the answer is not available, politely reply:
"Sorry, I don't have information about that."

College Information:

{college_info}

Question:
{question}
"""

    response = model.generate_content(prompt)

    print("\nAnswer:\n")
    print(response.text)
    
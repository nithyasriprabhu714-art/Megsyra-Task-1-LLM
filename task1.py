
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)


def generate_response(question):

    prompt = f"""
    Role: You are a professional AI assistant.

    Instructions:
    1. Understand the user's question.
    2. Provide accurate and relevant information.
    3. Organize the answer clearly.
    4. Use simple language.
    5. Mention uncertainty when necessary.

    User Question:
    {question}

    Generate a structured response:
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


def main():

    print("\n" + "=" * 50)
    print("       LLM POWERED APPLICATION")
    print("=" * 50)

    question = input("\nEnter your question: ").strip()

    if not question:
        print("Please enter a question.")
        return

    try:
        print("\nGenerating response...\n")

        answer = generate_response(question)

        print("=" * 50)
        print("AI GENERATED RESPONSE")
        print("=" * 50)
        print(answer)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()

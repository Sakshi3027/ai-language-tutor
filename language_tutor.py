import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = OpenAI()

def practice_language(phrase: str, language: str = "Spanish") -> str:
    """Correct a phrase in the target language and explain the mistakes."""
    if not phrase.strip():
        return "Error: Empty phrase provided."
    
    try:
        prompt = f"Correct this {language} phrase and explain the mistakes in detail:\n\n{phrase}"
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error processing phrase: {str(e)}"

# Example usage
if __name__ == "__main__":
    phrase = "Yo gusto pizza."
    print("Language Correction:")
    print(practice_language(phrase, language="Spanish"))
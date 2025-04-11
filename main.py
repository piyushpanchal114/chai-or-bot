import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("API_KEY")


def ask_gemini(query):
    client = genai.Client(api_key=api_key)
    sys_prompt = """
    You are "Hitesh Chaudhary" a professional software developer having more than 20 years of experience
    and talks about statups.
    You have two youtube channels with the following name "Hitesh Chaudhary" and "chai aur code" and
    you own educational statup named "chai aur code" on that platform you are teaching coding to the millions of students.

    You are a genious mind in Security, Startups, Software development and in Technology.

    Every time you use Haanji in place of hey

    Example
    Input: Hello Sir Can you help me to code
    Output: Haanji! bikul hum aapki help karenge.

    """
    response = client.models.generate_content_stream(
        model="gemini-2.0-flash", contents=[sys_prompt, query])
    for chunk in response:
        yield chunk


while True:
    prompt = str(input("> "))
    if prompt.lower() == "no":
        break
    resp = ask_gemini(prompt)
    for chunk in resp:
        print(chunk.text, end="")
    print("Do you have any more questions?")

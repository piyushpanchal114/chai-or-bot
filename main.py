import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("API_KEY")
project_id = os.environ.get("PROJECT_ID")


client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-2.0-flash", contents="hey!"
)

print(response.text)

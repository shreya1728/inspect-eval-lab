from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads OPENAI_API_KEY from a .env file (see .env.example)

MODEL_NAME = "gpt-6-luna"

client = OpenAI()

response = client.responses.create(
    model=MODEL_NAME,
    input="Write a haiku about summer",
)
print(response.output_text)
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # Load environment variables from a .env file
client = OpenAI()

response1 = client.responses.create(
    model="gpt-5",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response1.output_text)


response2 = client.chat.completions.create(
    model="gpt-5",
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

print(response2.choices[0].message.content)

from openai import OpenAI
from dotenv import load_dotenv
import requests

load_dotenv()

client = OpenAI()


def get_weather(city: str):
    url = f"https://wttr.in/{city}?format=%C+%t"

    response = requests.get(url)
    
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"

    return "something went wrong!"


weather_info = get_weather("Tokyo")

print(weather_info)


def main():
    user_input = input("> ")
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[{"role": "user", "content": user_input}]
    )
    print(f"response: {response.choices[0].message.content}")
    
# main()
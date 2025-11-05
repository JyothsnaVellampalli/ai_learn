from main import client


SYSTEM_PROMPT = "You are an mathematics expert, answer questions from maths only, say sorry and donot answer if the question is not mathematics question."

response = client.chat.completions.create(
    model="gpt-5",
    messages=[
        # system propmt
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "What is 2+2?"},
    ]
)

print(response.choices[0].message.content)
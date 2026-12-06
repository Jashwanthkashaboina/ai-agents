from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

chatHistory = []

while True :
    user_input = input("\nYou : ")

    if user_input.lower() in ['exit', 'bye', 'quit', 'goodbye'] :
        break

    chatHistory.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=chatHistory
    )

    chatHistory.append(
        {
            "role": "assistant",
            "content": response.choices[0].message.content
        }
    )

    print("Assistant : ", response.choices[0].message.content)
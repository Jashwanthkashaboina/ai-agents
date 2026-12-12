import os
import json
from openai import OpenAI
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY"),
)

chatHistory = []

MAX_STEPS = 5

chatHistory.append(
    {
        "role": "system",
        "content": "Act like a Senior Software Engineer who is guiding a fresher & Always answer within 50 words"
    }
)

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

    # Chained Tool Calling
    for step in range(MAX_STEPS) :

        response = client.chat.completions.create(
            model = os.getenv("MODEL"),
            messages = chatHistory,
            tools = TOOLS,
        )

        msg = response.choices[0].message

        if not msg.tool_calls :
            break

        chatHistory.append(msg)

        for tool_call in msg.tool_calls :
            func_name = tool_call.function.name
            func_args = {}

            try:
                func_args = json.loads(tool_call.function.arguments or "{}")
                fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
                result = fn(**func_args)
            except Exception as e :
                result = f"Error while running{func_name}: {e}"

            chatHistory.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })
    else :
        # Ran out of steps. Model never gave final answer
        fallback = "Sorry! I couldn't finish this in the step limit"
        chatHistory.append({
            "role": "assistant",
            "content": fallback
        })

        print("Assistant : ", fallback)
        continue

    chatHistory.append({
        "role": "assistant",
        "content": msg.content
    })

    print("Assistant : ", response.choices[0].message.content)
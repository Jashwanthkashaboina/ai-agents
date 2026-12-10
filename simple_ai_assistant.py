import os
import json
from openai import OpenAI
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

chatHistory = []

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

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=chatHistory,
        tools=TOOLS,
    )

    msg = response.choices[0].message

    if msg.tool_calls :
        chatHistory.append(msg)

        for tool_call in msg.tool_calls :
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments or "{}")
            fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
            result = fn(**func_args)

            chatHistory.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

        # 2nd call to LLM API
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=chatHistory,
            tools=TOOLS
        )

        msg = response.choices[0].message

    chatHistory.append({
        "role": "assistant",
        "content": msg.content
    })

    # print("Assistant : ", msg.content)



    chatHistory.append(
        {
            "role": "assistant",
            "content": response.choices[0].message.content
        }
    )

    print("Assistant : ", response.choices[0].message.content)
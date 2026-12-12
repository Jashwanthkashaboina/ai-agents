import os
from openai import OpenAI
from dotenv import load_dotenv
from utils.utilities import log
from tools import TOOLS, run_tool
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

        log(f"Step {step + 1}: model requested {len(msg.tool_calls)}")

        chatHistory.append(msg)

        for tool_call in msg.tool_calls :
            result = run_tool(tool_call)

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

    print("Assistant : ", (msg.content or ""))
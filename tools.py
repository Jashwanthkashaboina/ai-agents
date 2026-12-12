from datetime import datetime
from utils.utilities import log
import json
import requests 

def get_current_time() :
    return datetime.now().strftime("%d/%m/%Y, %H:%M:%S")

def get_city_weather(city) :
    url = f"https://wttr.in/{city}"
    response = requests.get(url, timeout=10)
    response.raise_for_status() # It will raise HTTPError if something goes wrong with response
    return response.text

def get_city_name():
    return "Bangalore"





TOOLS = [
    {
        # Tool - 1
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Returns current date and time",
            "parameters": {
                "type": "object",
                "properties": {}
            } 
        }
    }, 
    {
        # Tool - 2
        "type": "function",
        "function": {
            "name": "get_city_weather",
            "description": "Returns current weather of city. And always reply with in 30 words",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city"
                    }
                },
                # Mandatory Argument...Like this function may be called without argument
                # In order to prevent that we mention city must be required
                "required": ["city"] 
            }
        }
    },
    {
        # Tool - 3
        "type": "function",
        "function": {
            "name": "get_city_name",
            "description": "Use this when user enters my_city or where do I live this kind of!",
            "parameters":{
                "type": "object",
                "properties": {},
                
            },
        }
    },
]


# To use the function in future this mapping is required
FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_city_name": get_city_name
}


def run_tool(tool_call) :
    func_name = tool_call.function.name
    func_args = {}

    try:
        func_args = json.loads(tool_call.function.arguments or "{}")
        log(f"  {func_name}({func_args})")
        fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
        result = fn(**func_args)
    except Exception as e :
        result = f"Error while running{func_name}: {e}"

    log(f"  ->{result}")

    return str(result)
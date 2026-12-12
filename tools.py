from datetime import datetime
import requests 
def get_current_time() :
    return datetime.now().strftime("%d/%m/%Y, %H:%M:%S")

def get_city_weather(city) :
    url = f"https://wttr.in/{city}"
    response = requests.get(url, timeout=10)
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
                "properties": {
                    # "city": {
                    #     "type": "string",
                    #     "description": "Name of the city",
                    # },
                    # "country": {
                    #     "type": "string",
                    #     "description": "Name of the country"
                    # }
                }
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
            "paramerters":{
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
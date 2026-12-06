from datetime import datetime
def get_current_time() :
    return datetime.now().strftime("%d/%m/%Y, %H:%M:%S")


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
    }
]


# To use the function in future this mapping is required
FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time": get_current_time
}
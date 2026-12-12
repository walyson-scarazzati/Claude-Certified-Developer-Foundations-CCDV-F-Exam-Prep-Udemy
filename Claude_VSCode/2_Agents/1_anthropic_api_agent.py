from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()
from datetime import datetime

# Anthropic Client
client = Anthropic()


# Tools

# Weather Tool
def get_weather(location):

    """ This tool fetches the current weather for a given location """

    weather = {
        "Toronto" : "22°C, Sunny",
        "New York" : "18°C, Cloudy",
        "London" : "15°C, Rainy"
    }

    return weather.get(location, "Weather data not available for this location.")

# Datetime Tool
def get_current_datetime():

    """ This tool fetches the current date and time """
    
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")


# Tool Definition
tools = [

    {
        "name": "get_weather",
        "description": "Get the weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "get_current_datetime",
        "description": "Get the current local date and time.",
        "input_schema": {
            "type": "object",
            "properties": {}
        }
    }
]

user_input = input("Enter your query: ")

messages = [
    {
        "role": "user",
        "content": user_input
    }
]

while True:

    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1500,
        tools=tools,
        messages=messages
    )

    messages.append({
        "role": "assistant",
        "content": response.content
    })

    tool_used = False

    for block in response.content:

        # Claude wants to call a tool
        if block.type == "tool_use":

            tool_used = True

            if block.name == "get_weather":
                result = get_weather(block.input["city"])

            elif block.name == "get_current_datetime":
                result = get_current_datetime()

            else:
                result = "Unknown tool."

            messages.append({
                "role": "user",
                "content": [
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result
                    }
                ]
            })

    # Claude has finished reasoning
    if not tool_used:
        print("\nClaude:", response.content[0].text)
        break
import os
import json
from datetime import datetime

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


# ------------------------
# Tools
# ------------------------

def get_weather(city: str):
    """
    Dummy weather tool.
    Normally you'd call a real weather API.
    """
    weather = {
        "Toronto": "22°C, Sunny",
        "London": "18°C, Cloudy",
        "Delhi": "34°C, Hot",
        "New York": "26°C, Rainy"
    }

    return weather.get(city, "Weather data unavailable.")


def get_time():
    return datetime.now().strftime("%I:%M %p")


# ------------------------
# Tool Definitions
# ------------------------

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
        "name": "get_time",
        "description": "Get the current local time.",
        "input_schema": {
            "type": "object",
            "properties": {}
        }
    }
]


# ------------------------
# User Query
# ------------------------

user_question = input("You: ")

messages = [
    {
        "role": "user",
        "content": user_question
    }
]


# ------------------------
# Agent Loop
# ------------------------

while True:

    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=500,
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

            elif block.name == "get_time":
                result = get_time()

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
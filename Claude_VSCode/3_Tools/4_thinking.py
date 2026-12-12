from claude_agent_sdk import (
    tool, query, ClaudeAgentOptions, ResultMessage,
    create_sdk_mcp_server
)
import httpx
import asyncio


@tool(
        name= "get_temperature",
        description="Get the current temperature for a given latitude and longitude",
        input_schema={
            "latitude": float,
            "longitude": float  
        }
)
async def get_temperature(args:dict) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": args["latitude"],
                "longitude": args["longitude"],
                "current": "temperature_2m",
                "temperature_unit": "fahrenheit",
            },
        )
        data = response.json()

        return {
            "content" : [
                {"type":"text", "text": f"The current temperature is {data['current']['temperature_2m']}°F"}
            ]
        }


# Wrap the tools inside in-process MCP Server
weather_server = create_sdk_mcp_server(
    name = "weather_server",
    tools=[get_temperature]
)


async def main():

    options = ClaudeAgentOptions(
        mcp_servers = {"weather_server": weather_server},
        allowed_tools=["mcp__weather_server__get_temperature"],
        thinking={"type":"enabled","budget_tokens":10000}
    )

    async for message in query(
            options=options,
            prompt="What is the current temperature at Los Angeles?"):

        if isinstance(message,ResultMessage):
            print(message.result)


asyncio.run(main())
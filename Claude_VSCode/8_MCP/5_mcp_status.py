import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, SystemMessage, ResultMessage
from dotenv import load_dotenv
load_dotenv()
import os


async def main():

    options = ClaudeAgentOptions(
        setting_sources=["project"],
    )

    async for message in query(
        prompt="Hello",
        options=options
    ):
        if isinstance(message, SystemMessage) and message.subtype == "init":

            print("\n=== MCP SERVER STATUS ===")

            for server in message.data.get("mcp_servers", []):
                print(
                    f"Server: {server.get('name')}"
                    f" | Status: {server.get('status')}"
                )

            print("=========================\n")


asyncio.run(main())
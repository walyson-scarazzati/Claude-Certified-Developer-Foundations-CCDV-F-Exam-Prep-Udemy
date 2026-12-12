import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, SystemMessage
from dotenv import load_dotenv
load_dotenv()
import os

async def main():

    options = ClaudeAgentOptions(
        setting_sources=["project"],
    )

    async for message in query(prompt="...", options=options):
        if isinstance(message, SystemMessage) and message.subtype == "init":
            mcp_tools = [t for t in message.data.get("tools", []) if t.startswith("mcp__")]
            print("Available MCP tools:", mcp_tools)


asyncio.run(main())
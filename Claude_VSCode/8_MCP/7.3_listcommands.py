import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, SystemMessage
from dotenv import load_dotenv
load_dotenv()
import os

async def main():
    async for message in query(prompt="Hello Claude", options=ClaudeAgentOptions(setting_sources=["project"])):
        if isinstance(message, SystemMessage) and message.subtype == "init":
            print("Available commands:", message.data["slash_commands"])


asyncio.run(main())
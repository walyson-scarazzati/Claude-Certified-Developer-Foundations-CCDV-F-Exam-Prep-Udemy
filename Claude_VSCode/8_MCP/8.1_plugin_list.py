import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, SystemMessage
from dotenv import load_dotenv
load_dotenv()
import os

async def main():
    async for message in query(
        prompt="Hello",
        options=ClaudeAgentOptions(
            plugins=[{"type": "local", "path": "./my-first-plugin"}],
            setting_sources=['project']
        ),
    ):
        if isinstance(message, SystemMessage) and message.subtype == "init":
            # Check loaded plugins
            print("Plugins:", message.data.get("plugins"))

            # Plugin skills appear with the plugin name as a prefix
            print("Skills:", message.data.get("skills"))

            # Plugin commands use the same prefix, and skills appear here too
            print("Commands:", message.data.get("slash_commands"))


asyncio.run(main())
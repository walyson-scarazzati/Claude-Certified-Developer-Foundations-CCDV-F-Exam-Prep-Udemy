import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions
from claude_agent_sdk import (
    ClaudeSDKClient,
    ClaudeAgentOptions,
    AssistantMessage,
    ResultMessage,
    TextBlock,
)
from dotenv import load_dotenv
load_dotenv()
import os

session_id =  "your_session_id_here"

async def main():
    global session_id
    # Earlier session analyzed the code; now build on that analysis
    async for message in query(
        prompt="Now implement the refactoring you suggested",
        options=ClaudeAgentOptions(
            resume=session_id,
            allowed_tools=["Read", "Edit", "Write", "Glob", "Grep"],
        ),
    ):
        if isinstance(message, ResultMessage) and message.subtype == "success":
            print(message.result)
            session_id = message.session_id
            print(f"Updated session_id to: {session_id}")


asyncio.run(main())
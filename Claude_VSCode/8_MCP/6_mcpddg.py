from claude_agent_sdk import (
    tool, query, ClaudeAgentOptions, ResultMessage,
    create_sdk_mcp_server, AssistantMessage, ToolUseBlock, ToolResultBlock
)
import httpx
import asyncio
from dotenv import load_dotenv
load_dotenv()
import os


async def main():

    options = ClaudeAgentOptions(
        allowed_tools=["mcp__claude-code-docs__*", "mcp__ddg-search__*"],
        setting_sources=['project']
    )

    async for message in query(
            options=options,
            prompt="Use DDG Search to find information about Claude Code"):

        if isinstance(message, AssistantMessage):
            for block in message.content:

                if isinstance(block, ToolUseBlock):
                    print("\n TOOL CALLED")
                    print("Tool name:", block.name)
                    print("Tool input:", block.input)

                elif isinstance(block, ToolResultBlock):
                    print("\n TOOL RESULT")
                    print("Tool result:", block.content)

        elif isinstance(message, ResultMessage):
            print("\n FINAL RESULT")
            print(message.result)
        
        
asyncio.run(main())
from claude_agent_sdk import (
    query,
    ClaudeAgentOptions,
    ResultMessage,
    AssistantMessage,
    ToolUseBlock,
    ToolResultBlock,
    SystemMessage,
)

import asyncio
from dotenv import load_dotenv
load_dotenv()
import os

async def main():

    options = ClaudeAgentOptions(
        skills=["api-fetch","pdf"],
        setting_sources=["project"],
        allowed_tools=[
            "Read",
            "Write",
            "Edit",
            "Glob",
            "Grep",
            "Bash",
            "PowerShell",
            "Skill"
        ],
        permission_mode="bypassPermissions",
        model="claude-sonnet-5-5"
    )

    async for message in query(
        options=options,
        prompt="I want to extract text from the pdf file stored at 8_MCP/sample.pdf. Print the extracted text."
    ):

        # 1. Check initialization
        if isinstance(message, SystemMessage):
            if message.subtype == "init":
                print("\n=== INIT ===")

                print("Skills loaded:")
                for skill in message.data.get("skills", []):
                    print(skill)

        # 2. Check actual tool usage
        elif isinstance(message, AssistantMessage):

            for block in message.content:

                if isinstance(block, ToolUseBlock):

                    print("\n=== TOOL CALLED ===")
                    print("Tool name:", block.name)
                    print("Tool input:", block.input)

                    if block.name == "Skill":
                        print(">>> PDF SKILL WAS USED!")

                    
                elif isinstance(block, ToolResultBlock):

                    print("\n=== TOOL RESULT ===")
                    print("Tool result:", block.content)

        # 3. Final response
        elif isinstance(message, ResultMessage):

            print("\n=== FINAL RESULT ===")
            print(message.result)


asyncio.run(main())
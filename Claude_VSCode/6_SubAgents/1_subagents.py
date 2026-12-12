import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, AgentDefinition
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


my_sub_agents = {
    "code-reviewer": AgentDefinition(
                    # description tells Claude when to use this subagent
                    description="Expert code review specialist. Use for quality, security, and maintainability reviews.",
                    # prompt defines the subagent's behavior and expertise
                    prompt="""You are a code review specialist with expertise in security, performance, and best practices.
                    When reviewing code:
                    - Identify security vulnerabilities
                    - Check for performance issues
                    - Verify adherence to coding standards
                    - Suggest specific improvements

                    Be thorough but concise in your feedback.""",
                    # tools restricts what the subagent can do (read-only here)
                    tools=["Read", "Grep", "Glob"],
                    # model overrides the default model for this subagent
                    model="claude-sonnet-5-5",
                ),
    "code-generator": AgentDefinition(
                    description="Generates code based on specifications. Use for creating new code snippets.",
                    prompt="""You are a code generation specialist. Write code based on given requirements.
                    Focus on:
                    - Understanding specifications
                    - Writing clean and efficient code
                    - Following coding standards
                    - Providing explanations for your code""",
                    # Bash access lets this subagent run test commands
                    tools=["Bash", "Read", "Grep", "Write","Edit"],
                    model="claude-sonnet-5-5",
                )
}


async def main(user_query:str):

    # Main Agent    
    async for message in query(
        prompt = user_query,
        options = ClaudeAgentOptions(
            # Write "Agent" in order to specify a sub-agent to use
            allowed_tools=["Read","Write","Grep","Glob","Agent"],
            agents=my_sub_agents
        )
    ):
        if hasattr(message, "result"):
            print(message.result)

input_query = input("Enter your query: ")
asyncio.run(main(input_query))
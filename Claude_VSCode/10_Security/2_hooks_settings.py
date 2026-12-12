from claude_agent_sdk import query, ClaudeAgentOptions, HookMatcher, ResultMessage
import asyncio


async def main():

    async for message in query(
        prompt = "Please create a sample python file called hooks_example.py with some text written inside it.",
        options=ClaudeAgentOptions(
            setting_sources=["project"]
        )
    ):
        if isinstance(message, ResultMessage) and message.subtype == "success":
            print(message.result)

if __name__ == "__main__":
    asyncio.run(main())
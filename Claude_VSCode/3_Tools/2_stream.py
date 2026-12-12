from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage
from claude_agent_sdk.types import StreamEvent
import asyncio


async def main():

    options = ClaudeAgentOptions(
        include_partial_messages=True,
        allowed_tools=["Read", "Bash", "Grep"],
    )

    async for message in query(
        prompt = "List all the files in the codebase", options=options):

        if isinstance(message, StreamEvent):
            event = message.event

            if event.get("type") == "content_block_delta":
                delta = event.get("delta", {})
                if delta.get("type") == "text_delta":
                    print(delta.get("text", ""), end="", flush=True)

if __name__ == "__main__":
    asyncio.run(main())    
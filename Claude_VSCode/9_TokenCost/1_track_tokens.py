from claude_agent_sdk import query, ResultMessage
import asyncio
from dotenv import load_dotenv
load_dotenv()
import os

async def main():
    try:
        async for message in query(prompt="Hello"):
            if isinstance(message, ResultMessage):
                print(f"Total cost: ${message.total_cost_usd or 0}")
                print(f"Total Usage: ${message.usage or 0}")
                # print(f"Total Model Usage: {message.model_usage or 0}")
    except Exception as error:
        # A single-shot query() raises after yielding an error result. If the
        # failure was an error result, the branch above has already run;
        # connection or process failures yield no result message.
        print(f"Session ended with an error: {error}")


asyncio.run(main())
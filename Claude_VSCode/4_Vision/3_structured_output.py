from pydantic import BaseModel
from claude_agent_sdk import ClaudeAgentOptions, query, ResultMessage
import asyncio

class AsyncProgrammingAdvice(BaseModel):
    answer: str
    comments: str

async def main():

    options = ClaudeAgentOptions(
        output_format={
            "type": "json_schema",
            "schema": AsyncProgrammingAdvice.model_json_schema(),
        }
    )

    try: 
        async for message in query(
            prompt="What is the use await keyword in Python?",
            options=options):
            if isinstance(message, ResultMessage) and message.structured_output:
                plan = AsyncProgrammingAdvice.model_validate(message.structured_output)
                print("Answer:", plan.answer)
                print("Comments:", plan.comments)
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    asyncio.run(main())

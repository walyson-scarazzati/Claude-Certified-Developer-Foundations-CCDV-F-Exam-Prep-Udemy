from anthropic import Anthropic
import os
from dotenv import load_dotenv
load_dotenv()

client = Anthropic(
    # Optional 
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

user_message = "Hello, how are you?"

message = client.messages.create(
    max_tokens = 1000,
    messages=[
        {
            "role": "user",
            "content": user_message
        }
    ],
    model="claude-haiku-4-5"
)

for i in message.content:
    if i.type == "text":
        print(i.text)

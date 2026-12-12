import anthropic
import os 
from dotenv import load_dotenv
load_dotenv()
import base64

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

with open("llm_graph.png", "rb") as f:
    image_data = base64.b64encode(f.read()).decode()

message = client.messages.create(
    model="claude-opus-5",
    max_tokens=1000,
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type" : "image",
                    "source" : {
                        "type":"base64",
                        "media_type": "image/png",
                        "data":image_data
                    },
                },
                {
                    "type" : "text",
                    "text" : "Describe the image."
                }

            ]
        }
    ]

)


print(message.content)
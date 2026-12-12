import anthropic
import os 
from dotenv import load_dotenv
load_dotenv()

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

with open("llm_graph.png", "rb") as f:
    file_upload = client.beta.files.upload(file=("llm_graph.png",f,"image/png"))
    # file_upload = client.files.upload(file=("llm_graph.png",f,"image/png"))

message = client.messages.create(
    model="claude-opus-5",
    max_tokens=1000,
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type" : "image",
                    "source" : {"type":"file","file_id":file_upload.id},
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
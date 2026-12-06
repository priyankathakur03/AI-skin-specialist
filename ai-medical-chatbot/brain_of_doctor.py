import anthropic
from dotenv import load_dotenv
import os
load_dotenv()



api_key=os.environ.get("MINIMAX_API_KEY")
base_url="https://api.minimax.io/anthropic"
client = anthropic.Anthropic(api_key=api_key, base_url=base_url)

message = [
    {
        "role": "user",
        "content":[
            {
                "type": "text",
                "text": "Hello,what can you help me with?",            }
        ],
    }
]

response= client.messages.create(
    model="MINIMAX-M3",
    max_tokens=1000,
    messages=message,
)
print(response.content[0].text)
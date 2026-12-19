import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

DEVELOPER_NOTES = os.getenv('DEVELOPER_NOTES')

client = OpenAI()

def prompt():
    response = client.chat.completions.create(
        model="gpt-6.1-terra",
        reasoning_effort="medium",
        service_tier="fast",
        messages=[
                {
                    "role": "developer", 
                    "content": DEVELOPER_NOTES
                },
                {
                    "role": "user", 
                    "content": "Say hello in Swedish!"
                }
            ],
    )

    return response.choices[0].message.content

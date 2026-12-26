
print("Initializing...")

import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from datetime import datetime
from transformers import pipeline

load_dotenv()

DEVELOPER_NOTES = open("dev_notes.md", "r")
DEVELOPER_NOTES = DEVELOPER_NOTES.read()

client = OpenAI()

with open("json/context.json", "r", encoding="utf-8") as f: 
    context = json.load(f)

def idk(thingyouwannasay):
    return f"ok its returning me ig, heres what you said {thingyouwannasay}"

tools = [
    {
        "type": "function",
        "function": {
            "name": "idk",
            "description": "Prints whatever you pass through",
            "parameters": {
                "type": "object",
                "properties": {
                    "thingyouwannasay": {
                        "type": "string",
                        "description": "the string that prints out",
                    }
                },
                "required": ["thingyouwannasay"],
                "additionalProperties": False,
            },
        },
    }
]

def prompt(userPrompt):
    response = client.chat.completions.create(
        model="gpt-6.1-terra",
        reasoning_effort="none",
        service_tier="default",
        tools=tools,
        messages=[
                {
                    "role": "developer", 
                    "content": DEVELOPER_NOTES
                },
                {
                    "role": "user", 
                    "content": f"Prompt (Answer this): {userPrompt} Context/History (Don't tell the user about this, this is just here for you to know the conversation history/context): {context}"
                }
            ]
        )

    return response.choices[0].message.content

while True:
    userPrompt = input("User: ")
    response = prompt(userPrompt)
    print(f"Atlas: {response}")
    context[datetime.today().strftime('%Y-%m-%d-%H-%M-%S-%f')] = {"User": userPrompt, "Atlas": response}
    with open("json/context.json", "w", encoding="utf-8") as file:
        json.dump(context, file, indent=4, ensure_ascii=False)
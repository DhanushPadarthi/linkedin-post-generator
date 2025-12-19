from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import requests
import os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()
import json
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

url = "https://api.groq.com/openai/v1/chat/completions"
@app.post("/generatePost/")
async def generatePost(request: Request):
    res = await request.json()
    topic = res["topic"]
]
    payload = json.dumps({
            "messages": [
                {
                "role": "system",
                "content": "You are a helpful assistant."
                },
                {
                "role": "user",
                "content": topic,
                }
            ],
            "model": "llama-3.3-70b-versatile"
        })
    headers = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {os.getenv("GROQ_API_KEY")}'
    }

    response = requests.request("POST", url, headers=headers, data=payload)
    data = response.json()
    res = data['choices'][0]['message']['content']

    return {"post": res}













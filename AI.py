from fastapi import APIRouter
import json
import os
from typing import List
from pydantic import BaseModel
from pprint import pprint
from google import genai

AI_router=APIRouter(tags=["AI"])


class Email(BaseModel):
    email: str
    username: str
    topic:str

key = "AIzaSyA0T1hSV25xMTbludBoeV5NwgbpS8ejrlY"
client = genai.Client(api_key=key)

def send_to_gemini(text):

    model=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=f"generate an email considering following information {text}",
        config={
        "response_mime_type": "application/json",
        "response_json_schema":Email.model_json_schema(),
    }
    )
    data=model.text
    data=json.loads(data)
    pprint(data)
    return data

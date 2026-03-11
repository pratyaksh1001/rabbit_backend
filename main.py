from fastapi import FastAPI,Request
from starlette.middleware.cors import CORSMiddleware
import smtplib


company_mail="pratyakshtest2@gmail.com"

import AI


app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
)


app.include_router(AI.AI_router)

@app.post("/")
async def root():
    return {"message": "Hello World"}

@app.post("/lead")
async def lead(request: Request):
    data=await request.json()
    AI_res=AI.send_to_gemini(data["query"])
    return AI_res

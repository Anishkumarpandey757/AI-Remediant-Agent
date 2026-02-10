# chatbot/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from agent.process_all import process_all_models

app = FastAPI(title="Advanced Remediation Chatbot Agent")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the Advanced Remediation Chatbot Agent!"}

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    command = request.message.strip().lower()
    if command in ["remediate", "status"]:
        results = process_all_models()
        return {"response": results}
    else:
        return {"response": "Unknown command. Please use 'remediate' or 'status'."}

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "PDF RAG Chatbot Backend Running"}
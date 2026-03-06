from fastapi import FastAPI
import ollama

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI summarizer backend running"}

@app.post("/summarize")
def summarize(text: str):

    response = ollama.chat(
        model="gemma:2b",
        messages=[
            {
                "role": "user",
                "content": f"Summarize this text in bullet points:\n{text}"
            }
        ]
    )

    summary = response["message"]["content"]

    return {"summary": summary}
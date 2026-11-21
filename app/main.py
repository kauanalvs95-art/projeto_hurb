from fastapi import FastAPI

app = FastAPI(title="Challenge Bravo")

@app.get("/health")
def health():
    return {"status": "ok"}
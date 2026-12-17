from fastapi import FastAPI,requests,status,HTTPException

app = FastAPI()

@app.get ("/health")
def health():
    return{"status":"not ok"}
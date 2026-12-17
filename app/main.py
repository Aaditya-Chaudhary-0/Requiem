from fastapi import FastAPI,requests,status,HTTPException

healthy = False
app = FastAPI()

@app.get ("/health")
def health():
    if not healthy:
        raise HTTPException(
            status_code= 500,
            detail="server error simulation"
        )
    
    return{"status":"ok"}
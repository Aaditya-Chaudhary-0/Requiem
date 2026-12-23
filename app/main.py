from fastapi import FastAPI,requests,status,HTTPException

healthy = True
app = FastAPI()

@app.get ("/health")
def health():
    if not healthy:
        raise HTTPException(
            status_code= 500,
            detail="server error simulation"
        )
    
    return{"status":"ok"}

@app.post("/toggle{state}")
def toggle(status : bool):
    
    global healthy 
    healthy = status

    return {"healthy":healthy}
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import uvicorn
import json
from main import get_or_create_agent

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "healthy", "message": "Travel Concierge AI Agent"}

@app.post("/chat")
async def chat(request: dict):
    agent = get_or_create_agent()
    prompt = request.get("prompt", "")
    
    async def generate_response():
        stream = agent.stream_async(prompt)
        async for event in stream:
            if "data" in event and isinstance(event["data"], str):
                yield f"data: {json.dumps({'content': event['data']})}\n\n"
    
    return StreamingResponse(generate_response(), media_type="text/plain")

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

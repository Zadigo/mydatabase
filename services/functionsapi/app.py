import fastapi

app = fastapi.FastAPI(title="Functions API")


@app.get("/health")
async def health():
    return {"status": "ok"}

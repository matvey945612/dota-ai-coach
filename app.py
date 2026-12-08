
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI(title="Dota AI Coach API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "online", "app": "Dota AI Coach"}

@app.get("/match/{match_id}")
async def get_match(match_id: int):
    url = f"https://api.opendota.com/api/matches/{match_id}"

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(url)

    if response.status_code == 404:
        raise HTTPException(404, "Матч не найден")

    if response.status_code != 200:
        raise HTTPException(502, "Ошибка OpenDota")

    return response.json()
го

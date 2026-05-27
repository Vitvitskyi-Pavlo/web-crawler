import asyncio
from fastapi import APIRouter
from app.schemas.page import CrawlerStart
from app.services.crawler_service import start_crawler, stop_crawler, get_status

router = APIRouter()

@router.post("/start")
async def start(data: CrawlerStart):
    asyncio.create_task(start_crawler(data.url, data.depth))
    return {"message": f"Краулер запущено для {data.url}"}

@router.post("/stop")
def stop():
    # Зупиняємо краулер
    return stop_crawler()

@router.get("/status")
def status():
    return get_status()
import asyncio
from app.crawler.spider import crawl
from app.core.database import SessionLocal

crawler_status = {
    "is_running": False,
    "pages_crawled": 0,
    "current_url": "",
    "error": None,
    "stop_requested": False  # новий прапорець зупинки
}

async def start_crawler(url: str, depth: int):
    if crawler_status["is_running"]:
        return {"message": "Краулер вже працює"}

    # Скидаємо прапорець зупинки
    crawler_status["stop_requested"] = False
    crawler_status["is_running"] = True
    crawler_status["pages_crawled"] = 0
    crawler_status["current_url"] = url
    crawler_status["error"] = None

    db = SessionLocal()
    try:
        await crawl(url, depth, db, crawler_status)
    except Exception as e:
        crawler_status["error"] = str(e)
    finally:
        db.close()
        crawler_status["is_running"] = False

def stop_crawler():
    # Встановлюємо прапорець — краулер зупиниться після поточної сторінки
    crawler_status["stop_requested"] = True
    return {"message": "Зупинка краулера..."}

def get_status():
    return crawler_status
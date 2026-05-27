import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from sqlalchemy.orm import Session
from app.models.page import Page

async def crawl(start_url: str, depth: int, db: Session, crawler_status: dict):
    visited = set()
    queue = [(start_url, 0)]

    print(f"Краулер стартував: {start_url}")

    async with httpx.AsyncClient(timeout=10) as client:
        while queue:

            # Перевіряємо чи не натиснули стоп
            if crawler_status.get("stop_requested"):
                print("Краулер зупинено користувачем")
                break

            url, current_depth = queue.pop(0)

            if url in visited:
                continue

            if current_depth > depth:
                continue

            try:
                print(f"Обробляю: {url}")
                response = await client.get(url)

                if response.status_code != 200:
                    print(f"Помилка статусу {response.status_code}: {url}")
                    continue

                soup = BeautifulSoup(response.text, "html.parser")

                for tag in soup(["script", "style", "nav", "footer", "header"]):
                    tag.decompose()

                title = soup.title.string.strip() if soup.title else "Без заголовку"

                main = soup.find("article") or soup.find("main") or soup.find("div", class_="content")
                if main:
                    content = main.get_text(separator=" ", strip=True)[:500]
                else:
                    content = soup.get_text(separator=" ", strip=True)[:500]

                existing = db.query(Page).filter(Page.url == url).first()

                if not existing:
                    page = Page(url=url, title=title, content=content)
                    db.add(page)
                    db.commit()
                    # Оновлюємо лічильник і поточний url
                    crawler_status["pages_crawled"] += 1
                    crawler_status["current_url"] = url
                    print(f"Збережено: {title}")

                visited.add(url)

                for link in soup.find_all("a", href=True):
                    full_url = urljoin(url, link["href"])
                    if urlparse(full_url).netloc == urlparse(start_url).netloc:
                        if full_url not in visited:
                            queue.append((full_url, current_depth + 1))

            except Exception as e:
                print(f"Помилка: {url} → {e}")
                continue

    print("Краулер завершив роботу!")
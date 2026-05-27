from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Схема для відображення сторінки
class PageSchema(BaseModel):
    id: int
    url: str
    title: Optional[str] = None
    content: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

# Схема для запуску краулера
class CrawlerStart(BaseModel):
    # Стартова адреса з якої починаємо обхід
    url: str
    # Глибина обходу (скільки рівнів посилань обходити)
    depth: int = 2

# Схема для пошукового запиту
class SearchQuery(BaseModel):
    # Текст який шукаємо
    query: str
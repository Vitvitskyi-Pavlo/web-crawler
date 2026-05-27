from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime, timezone, timedelta
from app.core.database import Base

# Київський часовий пояс UTC+3
KYIV_TZ = timezone(timedelta(hours=3))

class Page(Base):
    # Назва таблиці в базі даних
    __tablename__ = "pages"

    # Унікальний номер кожної сторінки (автоматично)
    id = Column(Integer, primary_key=True, index=True)

    # Адреса сторінки (наприклад https://example.com)
    url = Column(String, unique=True, index=True)

    # Заголовок сторінки (те що в <title>)
    title = Column(String, nullable=True)

    # Весь текст зі сторінки
    content = Column(Text, nullable=True)

    # Коли сторінку було проіндексовано (київський час)
    created_at = Column(DateTime, default=lambda: datetime.now(KYIV_TZ))
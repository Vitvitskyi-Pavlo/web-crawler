from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.search_service import search_pages, get_all_pages, get_page_by_id, delete_all_pages

# Створюємо роутер для пошуку
router = APIRouter()

@router.get("/")
def search(query: str, db: Session = Depends(get_db)):
    # Шукаємо сторінки по запиту
    results = search_pages(query, db)
    return results

@router.get("/pages")
def get_pages(db: Session = Depends(get_db)):
    # Повертаємо всі проіндексовані сторінки
    return get_all_pages(db)

@router.get("/pages/{page_id}")
def get_page(page_id: int, db: Session = Depends(get_db)):
    # Повертаємо одну сторінку по id
    return get_page_by_id(page_id, db)

@router.delete("/pages")
def delete_pages(db: Session = Depends(get_db)):
    # Видаляємо всі сторінки
    return delete_all_pages(db)
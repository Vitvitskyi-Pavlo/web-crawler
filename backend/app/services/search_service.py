from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from app.models.page import Page

def search_pages(query: str, db: Session):
    # Шукаємо без урахування регістру (великі/маленькі літери)
    results = db.query(Page).filter(
        or_(
            func.lower(Page.title).contains(query.lower()),
            func.lower(Page.content).contains(query.lower())
        )
    ).all()
    return results

def get_all_pages(db: Session):
    return db.query(Page).all()

def get_page_by_id(page_id: int, db: Session):
    return db.query(Page).filter(Page.id == page_id).first()

def delete_all_pages(db: Session):
    db.query(Page).delete()
    db.commit()
    return {"message": "Всі сторінки видалено"}
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Адреса нашої бази даних (просто файл database.db)
DATABASE_URL = "sqlite:///./database.db"

# Створюємо підключення до бази даних
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}  # потрібно для FastAPI
)

# Створюємо шаблон сесії (пропуск до бази даних)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Батьківський клас для всіх таблиць
Base = declarative_base()

# Функція яка відкриває і закриває базу даних
def get_db():
    db = SessionLocal()  # відкриваємо базу даних
    try:
        yield db          # працюємо з базою даних
    finally:
        db.close()        # закриваємо базу даних
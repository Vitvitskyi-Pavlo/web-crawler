from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.api.routes import crawler, search


Base.metadata.create_all(bind=engine)


app = FastAPI(title="Веб краулер")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Підключаємо роутери
app.include_router(crawler.router, prefix="/crawler", tags=["crawler"])
app.include_router(search.router, prefix="/search", tags=["search"])

@app.get("/")
def root():
    return {"message": "Веб краулер працює!"}
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routes import event_routes
from app.routes import auth_routes
from fastapi.staticfiles import StaticFiles
from app.routes import upload_routes
from app.routes import news_routes
from app.routes import document_routes
from app.routes import schedule_routes



app = FastAPI()

# 🔥 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router)
app.include_router(event_routes.router)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(upload_routes.router)

app.include_router(news_routes.router)

app.include_router(document_routes.router)

app.include_router(schedule_routes.router)


@app.get("/")
def root():
    return {"message": "API emisora funcionando"}
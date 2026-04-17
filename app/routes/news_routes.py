from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.news import News
from app.schemas.news_schema import NewsCreate, NewsResponse
from app.services.auth_dependency import get_current_user

router = APIRouter(prefix="/news", tags=["News"])


# Crear noticia
@router.post("/", response_model=NewsResponse)
def create_news(
    news: NewsCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    new_news = News(**news.dict())

    db.add(new_news)
    db.commit()
    db.refresh(new_news)

    return new_news


# Obtener todas
@router.get("/", response_model=list[NewsResponse])
def get_all_news(db: Session = Depends(get_db)):
    return db.query(News).order_by(News.created_at.desc()).all()


# Obtener una
@router.get("/{news_id}", response_model=NewsResponse)
def get_news(news_id: int, db: Session = Depends(get_db)):
    news = db.query(News).filter(News.id == news_id).first()

    if not news:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")

    return news


# Actualizar
@router.put("/{news_id}", response_model=NewsResponse)
def update_news(
    news_id: int,
    updated_news: NewsCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    news = db.query(News).filter(News.id == news_id).first()

    if not news:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")

    for key, value in updated_news.dict().items():
        setattr(news, key, value)

    db.commit()
    db.refresh(news)

    return news


# Eliminar
@router.delete("/{news_id}")
def delete_news(
    news_id: int,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    news = db.query(News).filter(News.id == news_id).first()

    if not news:
        raise HTTPException(status_code=404, detail="Noticia no encontrada")

    db.delete(news)
    db.commit()

    return {"message": "Noticia eliminada"}
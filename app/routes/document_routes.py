import os
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.document import Document
from app.schemas.document_schema import DocumentCreate, DocumentResponse
from app.services.auth_dependency import get_current_user

router = APIRouter(prefix="/documents", tags=["Documents"])


# Crear documento
@router.post("/", response_model=DocumentResponse)
def create_document(
    document: DocumentCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    new_doc = Document(**document.dict())

    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)

    return new_doc


# Obtener todos
@router.get("/", response_model=list[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    return db.query(Document).order_by(Document.created_at.desc()).all()


# Obtener uno
@router.get("/{doc_id}", response_model=DocumentResponse)
def get_document(doc_id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == doc_id).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Documento no encontrado")

    return doc


# Actualizar
@router.put("/{doc_id}", response_model=DocumentResponse)
def update_document(
    doc_id: int,
    updated_doc: DocumentCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    doc = db.query(Document).filter(Document.id == doc_id).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Documento no encontrado")

    for key, value in updated_doc.dict().items():
        setattr(doc, key, value)

    db.commit()
    db.refresh(doc)

    return doc


# Eliminar
@router.delete("/{doc_id}")
def delete_document(
    doc_id: int,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    doc = db.query(Document).filter(Document.id == doc_id).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Documento no encontrado")

    # eliminar archivo físico si existe
    if doc.file_path and os.path.exists(doc.file_path):
        os.remove(doc.file_path)

    db.delete(doc)
    db.commit()

    return {"message": "Documento eliminado"}
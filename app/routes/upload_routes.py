from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from app.services.file_service import save_file
from app.services.auth_dependency import get_current_user

router = APIRouter(prefix="/upload", tags=["Upload"])


# Subir imagen (PROTEGIDO)
@router.post("/image")
def upload_image(
    file: UploadFile = File(...),
    user: str = Depends(get_current_user)
):
    try:
        file_path = save_file(
            file,
            folder="images",
            allowed_types=["image/jpeg", "image/png", "image/jpg"]
        )

        return {"file_path": file_path}

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Subir PDF (PROTEGIDO)
@router.post("/document")
def upload_document(
    file: UploadFile = File(...),
    user: str = Depends(get_current_user)
):
    try:
        file_path = save_file(
            file,
            folder="documents",
            allowed_types=["application/pdf"]
        )

        return {"file_path": file_path}

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
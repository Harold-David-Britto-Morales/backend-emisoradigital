import os
import shutil
from fastapi import UploadFile
from uuid import uuid4

UPLOAD_DIR = "uploads"
MAX_SIZE = 5 * 1024 * 1024  # 5MB


def save_file(file: UploadFile, folder: str, allowed_types: list):

    # Validar tipo
    if file.content_type not in allowed_types:
        raise ValueError("Tipo de archivo no permitido")

    # Validar tamaño
    file.file.seek(0, 2)
    size = file.file.tell()
    file.file.seek(0)

    if size > MAX_SIZE:
        raise ValueError("Archivo demasiado grande")

    # Generar nombre único
    extension = file.filename.split(".")[-1]
    filename = f"{uuid4()}.{extension}"

    file_path = os.path.join(UPLOAD_DIR, folder, filename)

    # Guardar archivo
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return file_path
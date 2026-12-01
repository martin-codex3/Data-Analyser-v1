import shutil
from pathlib import Path

from fastapi import UploadFile

DOCUMENT_UPLOAD_DIR = Path("static/media/documents/")


def upload_single_document(file: UploadFile):
    DOCUMENT_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    filepath = DOCUMENT_UPLOAD_DIR / file.filename

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "filename": file.filename,
        "size": file.size,
        "content type": file.content_type,
        "file path": filepath,
    }

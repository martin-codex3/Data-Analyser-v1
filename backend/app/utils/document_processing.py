import shutil
import uuid
from datetime import UTC, datetime
from pathlib import Path

from fastapi import UploadFile

DOCUMENT_UPLOAD_DIR = Path("static/media/documents/")


def upload_single_document(file: UploadFile):
    DOCUMENT_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    # we will create a unique filename
    file_txt = Path(file.filename).suffix
    unique_filename = f"{uuid.uuid4().hex}{file_txt}"
    filepath = DOCUMENT_UPLOAD_DIR / unique_filename

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return unique_filename

from pathlib import Path

from fastapi import File, UploadFile

DOCUMENT_UPLOAD_DIR = Path("static/media/documents/")


def upload_documents(file: UploadFile = File):
    DOCUMENT_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    with DOCUMENT_UPLOAD_DIR.open("wb") as original:
        while contents := file.file.read(1024 * 1024):
            original.write(contents)

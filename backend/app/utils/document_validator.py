from pathlib import Path

from fastapi import UploadFile


class DocumentValidator:
    def __init__(self, max_size: int = 10 * 1024 * 1024):
        self.max_size = max_size
        self.allowed_extension = {".pdf", ".json", ".csv", ".excel", ".txt"}

    async def validate_file(self, file: UploadFile) -> dict:
        """This will validate the uploaded file before saving"""
        result: dict = {"valid": bool, "errors": []}

        # we will check the if it is empty
        if not file.filename or file.filename.strip == "":
            result["valid"] = False
            result["errors"].append("No file selected")
            return result

        # we will first check the file extension
        file_extension = Path(file.filename).suffix.lower
        if file_extension not in self.allowed_extension:
            result["valid"] = False
            result["errors"] = result["errors"].append(
                "Not allowed use: .pdf, .json, .excel, .csv or .txt"
            )

        # we will read the contents here
        content = await file.read()
        await file.seek(0)

        file_size = len(content)
        if file_size > self.max_size:
            result["valid"] = False
            result["errors"].append(
                f"The uploaded file is too large the maximu size is: {self.max_size}mb"
            )
        return result

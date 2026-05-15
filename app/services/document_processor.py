import fitz
import re


class DocumentProcessor:

    @staticmethod
    def clean_text(text: str) -> str:

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    @staticmethod
    def extract_text_from_pdf(file_path: str) -> str:

        doc = fitz.open(file_path)

        text = ""

        for page in doc:

            text += page.get_text()

        cleaned_text = DocumentProcessor.clean_text(text)

        return cleaned_text
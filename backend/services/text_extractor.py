import pdfplumber
import pytesseract
from pdf2image import convert_from_path
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Set Tesseract path if needed (Windows default)
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class TextExtractor:
    @staticmethod
    def extract_text(file_path):
        """
        Extracts text from a PDF file.
        Tries digital extraction first. If text is sparse, falls back to OCR.
        """
        text = ""
        method = "digital"
        
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            
            # Heuristic: If extracted text is very short relative to page count, try OCR
            if len(text.strip()) < 50:  # Threshold can be adjusted
                logger.info("Digital extraction yielded little text. Attempting OCR...")
                text = TextExtractor.extract_text_ocr(file_path)
                method = "ocr"
                
        except Exception as e:
            logger.error(f"Error in digital extraction: {e}")
            # Fallback to OCR on error
            text = TextExtractor.extract_text_ocr(file_path)
            method = "ocr"
            
        return text, method

    @staticmethod
    def extract_text_ocr(file_path):
        """
        Convert PDF to images and run OCR.
        """
        text = ""
        try:
            # Poppler path might be needed for Windows users if not in PATH
            # images = convert_from_path(file_path, poppler_path=r'C:\Program Files\poppler-xx\bin')
            images = convert_from_path(file_path)
            
            for i, image in enumerate(images):
                page_text = pytesseract.image_to_string(image)
                text += page_text + "\n"
                
        except Exception as e:
            logger.error(f"Error in OCR extraction: {e}")
            return ""
            
        return text

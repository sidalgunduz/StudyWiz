import os

import google.generativeai as genai
import pytesseract
from dotenv import load_dotenv


load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL_NAME = "gemini-2.5-flash-lite"

TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def configure_gemini():
    if GOOGLE_API_KEY:
        genai.configure(api_key=GOOGLE_API_KEY)


def configure_tesseract():
    if os.path.exists(TESSERACT_PATH):
        pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
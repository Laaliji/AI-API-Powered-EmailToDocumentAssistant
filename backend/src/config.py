import os
import logging
from dotenv import load_dotenv
import google.generativeai as genai

def setup_logging():
    # Configure logging format and level
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def setup_gemini():
    # Load the API key from the .env file and set up the generative model
    load_dotenv()
    GOOGLE_API_KEY = os.getenv('GENAI_API_KEY')
    genai.configure(api_key=GOOGLE_API_KEY)
    return genai.GenerativeModel('gemini-pro')
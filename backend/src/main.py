from .config import setup_logging, setup_gemini
from .gmail_utils import setup_gmail_api
from .email_processor import process_emails

def main():
    setup_logging() # Initialize logging
    
    try:
        # Setup Gmail API and Gemini model
        api_resource = setup_gmail_api()
        model = setup_gemini()
        
        process_emails(api_resource, model)
        
    except Exception as e:
        logging.error(f"Error in main function: {e}")

if __name__ == "__main__":
    main()
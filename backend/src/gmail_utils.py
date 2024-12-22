from langchain_community.tools.gmail.utils import build_resource_service, get_gmail_credentials
from googleapiclient.discovery import build
import logging

def setup_gmail_api():
    # Initialize the Gmail API with the credentials
    try:
        credentials = get_gmail_credentials(
            token_file='token.json',
            scopes=['https://mail.google.com/'],
            client_secrets_file='credentials.json'
        )
        api_resource = build_resource_service(credentials=credentials)
        logging.info("Gmail API credentials loaded successfully")
        return api_resource
    except Exception as e:
        logging.error(f"Error setting up Gmail credentials: {e}")
        raise

def mark_email_as_read(api_resource, email_id):

    # Mark the email as read and processed
    try:
        api_resource.users().messages().modify(
            userId="me",
            id=email_id,
            body={'addLabelIds': ['Processed']}
        ).execute()
        logging.info(f"Email marked as processed: {email_id}")
        return True
    except Exception as e:
        logging.error(f"Error marking email as processed: {e}")
        return False
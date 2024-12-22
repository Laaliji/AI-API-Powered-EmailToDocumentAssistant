from langchain_community.tools.gmail.search import GmailSearch
import logging
from .utils.text_utils import clean_text, is_education_related
from .analyzers.gemini_analyzer import analyze_with_gemini
from .email_sender import create_missing_info_email, send_certificate_email
from .gmail_utils import mark_email_as_read

def fetch_and_filter_emails(api_resource):
    """Fetch last 10 emails and filter education-related ones."""
    logging.info("Starting to fetch and filter emails")
    
    try:
        search = GmailSearch(api_resource=api_resource)
        emails = search('in:inbox')
        logging.info(f"Found {len(emails)} emails in inbox")
        
        filtered_mails = []
        for email in emails[:10]:
            try:
                message = api_resource.users().messages().get(userId="me", id=email["id"]).execute()
                headers = message["payload"].get("headers", [])
                
                def extract_header(name):
                    return next((header["value"] for header in headers 
                            if header["name"].lower() == name.lower()), "")

                subject = extract_header("Subject")
                body = message["snippet"]
                sender = extract_header("From")
                
                if is_education_related(subject, body):
                    mail_data = {
                        "id": email["id"],
                        "sender": sender,
                        "subject": subject,
                        "body": body,
                        "labelIds": message.get("labelIds", [])
                    }
                    filtered_mails.append(mail_data)
            
            except Exception as e:
                logging.error(f"Error processing individual email: {e}")
                continue
        
        return filtered_mails
    
    except Exception as e:
        logging.error(f"Error in fetch_and_filter_emails: {e}")
        return []

def process_emails(api_resource, model):
    """Main function to process emails and send certificates."""
    logging.info("Starting email processing")
    
    try:
        education_emails = fetch_and_filter_emails(api_resource)
        logging.info(f"Processing {len(education_emails)} education-related emails")
        
        for email in education_emails:
            try:
                if "Processed" in email.get("labelIds", []):
                    logging.info(f"Skipping already processed email: {email['id']}")
                    continue
                
                email_text = clean_text(email['subject'] + "\n" + email['body'])
                student_info = analyze_with_gemini(model, email_text)
                
                missing_fields = []
                if not student_info:
                    missing_fields = ["name", "institution", "birth_date"]
                else:
                    if not student_info.get("name"): missing_fields.append("name")
                    if not student_info.get("institution"): missing_fields.append("institution")
                    if not student_info.get("birth_date"): missing_fields.append("birth_date")
                
                if missing_fields:
                    if create_missing_info_email(api_resource, email['sender'], student_info, missing_fields):
                        api_resource.users().messages().modify(
                            userId="me",
                            id=email['id'],
                            body={'addLabelIds': ['Waiting_For_Info']}
                        ).execute()
                    continue
                
                try:
                    from certificates import generate_certificate
                    certificate_path = generate_certificate(
                        student_info["name"],
                        student_info["institution"],
                        student_info.get("birth_date")
                    )
                    
                    if send_certificate_email(api_resource, email['sender'], student_info, certificate_path):
                        mark_email_as_read(api_resource, email['id'])
                    
                    if os.path.exists(certificate_path):
                        os.remove(certificate_path)
                
                except Exception as e:
                    logging.error(f"Error in certificate generation/sending: {e}")
                    continue
                
            except Exception as e:
                logging.error(f"Error processing individual email: {e}")
                continue
                
    except Exception as e:
        logging.error(f"Error in main process_emails function: {e}")

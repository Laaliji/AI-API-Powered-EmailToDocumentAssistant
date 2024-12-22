import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import logging

def create_missing_info_email(api_resource, sender, student_info, missing_fields):
    """Create and send an email requesting missing information."""
    message = MIMEMultipart()
    message['to'] = sender
    message['subject'] = "Information complémentaire requise / Additional Information Required"

    field_translations = {
        "name": "nom complet / full name",
        "institution": "établissement ou école / institution or school",
        "birth_date": "date de naissance / birth date"
    }
    
    missing_fields_text = "\n".join(f"- {field_translations[field]}" for field in missing_fields)

    body = f"""
    Bonjour,

    Nous avons bien reçu votre demande d'attestation. Cependant, il nous manque certaines informations pour générer votre document. Merci de nous fournir les informations suivantes:

    {missing_fields_text}

    Veuillez répondre à cet email en incluant les informations manquantes.

    Cordialement,
    Service de Scolarité

    -------------------

    Hello,

    We have received your certificate request. However, we are missing some information needed to generate your document. Please provide the following information:

    {missing_fields_text}

    Please reply to this email with the missing information.

    Best regards,
    Student Services
    """

    message.attach(MIMEText(body, 'plain'))
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
    
    try:
        api_resource.users().messages().send(
            userId="me",
            body={'raw': raw_message}
        ).execute()
        logging.info(f"Missing information request sent to {sender}")
        return True
    except Exception as e:
        logging.error(f"Error sending missing information request: {e}")
        return False

def send_certificate_email(api_resource, recipient_email, student_info, certificate_path):
    """Send the generated certificate to the student via email."""
    try:
        message = MIMEMultipart()
        message['to'] = recipient_email
        message['subject'] = "Votre Attestation de Scolarité"

        body = f"""
        Bonjour {student_info['name']},

        Veuillez trouver ci-joint votre attestation de scolarité pour l'année académique en cours.

        Cordialement,
        Service de Scolarité
        {student_info['institution']}

        -------------------

        Hello {student_info['name']},

        Please find attached your school certificate for the current academic year.

        Best regards,
        Student Services
        {student_info['institution']}
        """

        message.attach(MIMEText(body, 'plain'))

        with open(certificate_path, 'rb') as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
            
        encoders.encode_base64(part)
        
        part.add_header(
            'Content-Disposition',
            f'attachment; filename="{os.path.basename(certificate_path)}"'
        )
        
        message.attach(part)

        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        
        api_resource.users().messages().send(
            userId="me",
            body={'raw': raw_message}
        ).execute()

        logging.info(f"Certificate sent successfully to {recipient_email}")
        return True

    except Exception as e:
        logging.error(f"Error sending email: {e}")
        return False
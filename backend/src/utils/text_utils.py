import html

def clean_text(text):
    """Clean and decode HTML entities from text."""
    text = html.unescape(text)
    text = ' '.join(text.split())
    return text

def is_education_related(subject, body):
    """Check if the email is related to educational certificates."""
    education_keywords = [
        'scolarité', 'scolaire', 'certificat', 'attestation', 
        'étudiant', 'école', 'université', 'diplôme', 'education',
        'student', 'school', 'certificate', 'attestation', 'relevé',
        'notes', 'transcript'
    ]
    
    text = (subject + " " + body).lower()
    return any(keyword in text for keyword in education_keywords)
# AI API Powered Email to Document Assistant

**Collaborators**

- [Abdessamad Hnioua](https://github.com/hnioua)
- [Hamza Ouadoud](https://github.com/hamzaODprogramer)

**Overview**

This repository houses an intelligent agent designed to automate document generation from email content. By leveraging advanced natural language processing techniques, this agent can effectively parse incoming emails, extract relevant information, and generate professional documents such as:

- **Personalized Recommendation Letters**
- **Detailed Person Profiles**
- **Custom Reports**
- **And more...**

**Key Features:**

- **Email Parsing:** Accurately extracts key information from email content.
- **Document Generation:** Creates well-formatted and professional documents.
- **Customization:** Allows for tailoring document templates to specific needs.
- **Flexibility:** Handles a wide range of email formats and content types.

**Getting Started**

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/Laaliji/AI-API-Powered-EmailToDocumentAssistant.git](https://github.com/Laaliji/AI-API-Powered-EmailToDocumentAssistant.git)
   ```

# Email Processing Flow

- `main.py` starts execution
- Logging is set up
- Gmail API is initialized
- Gemini AI model is initialized
- Email processing begins:
  - Fetch and filter emails
  - For each education-related email:
    - Check if already processed
    - Clean and analyze text
    - Check for missing information
    - Either:
      - Send request for missing information OR
      - Generate and send certificate
    - Mark email as processed
    - Clean up any temporary files
- Process completes

## Required Dependencies

- `token.json` - Gmail API authentication token
- `credentials.json` - Gmail API credentials
- `.env` file with `GENAI_API_KEY` - For Gemini access
- `certificates.py` module - For certificate generation

_Note: Error handling is implemented at each step with logging for debugging and monitoring._

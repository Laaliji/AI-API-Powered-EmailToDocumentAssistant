import logging
import json
import re

def analyze_with_gemini(model, email_text):
    """Use Gemini to extract student information from email text."""
    try:
        prompt = f"""
        Analyze this email and extract the following information in JSON format:
        - Student's full name
        - Institution/School name
        - Birth date (if mentioned)
        - Additional information (if relevant)

        Email content:
        {email_text}

        Respond only with a JSON object containing these keys:
        {{"name": "", "institution": "", "birth_date": "", "additional_info": ""}}
        """
        # Generate response from Gemini
        response = model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Extract JSON from Gemini response
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            json_str = json_match.group(0)
            student_info = json.loads(json_str)
            logging.info(f"Gemini extracted information: {student_info}")
            return student_info
        else:
            logging.error("No JSON found in Gemini response")
            return None

    except Exception as e:
        logging.error(f"Error in Gemini analysis: {e}")
        return None

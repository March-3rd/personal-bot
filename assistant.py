import openai, os
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def summarize_emails(email_list):
    email_texts = "\n\n".join([f"From: {e['from']['emailAddress']['name']} - {e['subject']}" for e in email_list])
    prompt = f"Summarize the following emails briefly:\n{email_texts}"
    
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()

def generate_auto_reply(subject):
    prompt = f"Write a short polite auto-reply for an email with subject: '{subject}'."
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()

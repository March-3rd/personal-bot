from fastapi import FastAPI
from mail_helper import get_today_emails, send_reply
from assistant import summarize_emails, generate_auto_reply

app = FastAPI()

@app.get("/summary")
def summarize_today_emails():
    emails = get_today_emails()
    summary = summarize_emails(emails)
    return {"summary": summary}

@app.post("/auto-reply")
def auto_reply():
    emails = get_today_emails()
    for e in emails:
        subject = e["subject"]
        message_id = e["id"]
        if "meeting" in subject.lower() or "follow up" in subject.lower():
            reply = generate_auto_reply(subject)
            send_reply(message_id, reply)
    return {"message": "Auto replies sent successfully."}

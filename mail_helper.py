import requests, msal, datetime, os
from dotenv import load_dotenv

load_dotenv()

TENANT_ID = os.getenv("TENANT_ID")
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
USER_EMAIL = os.getenv("USER_EMAIL")

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPES = ["https://graph.microsoft.com/.default"]
GRAPH_API = "https://graph.microsoft.com/v1.0"

def get_token():
    app = msal.ConfidentialClientApplication(
        CLIENT_ID, authority=AUTHORITY, client_credential=CLIENT_SECRET
    )
    result = app.acquire_token_silent(SCOPES, account=None)
    if not result:
        result = app.acquire_token_for_client(scopes=SCOPES)
    return result["access_token"]

def get_today_emails():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}
    today = datetime.datetime.utcnow().date()
    url = f"{GRAPH_API}/me/messages?$filter=receivedDateTime ge {today}T00:00:00Z"
    resp = requests.get(url, headers=headers)
    return resp.json().get("value", [])

def send_reply(message_id, reply_text):
    token = get_token()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    data = {"comment": reply_text}
    url = f"{GRAPH_API}/me/messages/{message_id}/createReply"
    r = requests.post(url, headers=headers)
    if r.status_code == 201:
        reply_id = r.json()["id"]
        send_url = f"{GRAPH_API}/me/messages/{reply_id}/send"
        requests.post(send_url, headers=headers)

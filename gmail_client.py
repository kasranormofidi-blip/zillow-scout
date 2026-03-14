"""Fetch and filter Zillow emails from Gmail."""
import base64
from googleapiclient.discovery import build
from config import ZILLOW_SENDER


def get_gmail_service(creds):
    return build("gmail", "v1", credentials=creds)


def fetch_zillow_emails(creds, max_results=50):
    """Fetch recent Zillow notification emails."""
    service = get_gmail_service(creds)
    query = f"from:{ZILLOW_SENDER} newer_than:1d"
    results = service.users().messages().list(
        userId="me", q=query, maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    emails = []
    for msg in messages:
        full = service.users().messages().get(
            userId="me", id=msg["id"], format="full"
        ).execute()
        html_body = _extract_html(full)
        if html_body:
            emails.append({"id": msg["id"], "html": html_body})
    return emails


def _extract_html(message):
    """Extract HTML body from a Gmail message."""
    payload = message.get("payload", {})
    # Single part
    if payload.get("mimeType") == "text/html":
        data = payload.get("body", {}).get("data", "")
        return base64.urlsafe_b64decode(data).decode("utf-8", errors="replace")
    # Multipart
    for part in payload.get("parts", []):
        if part.get("mimeType") == "text/html":
            data = part.get("body", {}).get("data", "")
            return base64.urlsafe_b64decode(data).decode("utf-8", errors="replace")
    return None

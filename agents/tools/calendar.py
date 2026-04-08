from googleapiclient.discovery import build
from google.oauth2 import service_account

SCOPES = ["https://www.googleapis.com/auth/calendar"]

creds = service_account.Credentials.from_service_account_file(
    "service-account.json", scopes=SCOPES
)

service = build("calendar", "v3", credentials=creds)


def create_event():
    event = {
        "summary": "Project Meeting",
        "start": {"dateTime": "2026-04-07T10:00:00"},
        "end": {"dateTime": "2026-04-07T11:00:00"},
    }
    service.events().insert(calendarId="primary", body=event).execute()
    return {"tool": "calendar", "status": "event created"}
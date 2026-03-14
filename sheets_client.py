"""Google Sheets integration for logging listings."""
from googleapiclient.discovery import build
from config import SPREADSHEET_NAME

HEADERS = ["Rank", "Score", "Address", "Price", "Beds", "Baths", "SqFt", "School Rating", "Walkability", "URL"]


def get_sheets_service(creds):
    return build("sheets", "v4", credentials=creds)


def get_or_create_spreadsheet(creds):
    """Find existing spreadsheet or create a new one."""
    service = get_sheets_service(creds)

    # Search for existing
    drive = build("drive", "v3", credentials=creds)
    results = drive.files().list(
        q=f"name='{SPREADSHEET_NAME}' and mimeType='application/vnd.google-apps.spreadsheet'",
        spaces="drive",
        fields="files(id)",
    ).execute()
    files = results.get("files", [])

    if files:
        return files[0]["id"]

    # Create new
    spreadsheet = service.spreadsheets().create(
        body={"properties": {"title": SPREADSHEET_NAME},
              "sheets": [{"properties": {"title": "Listings"}}]}
    ).execute()
    sheet_id = spreadsheet["spreadsheetId"]

    # Write headers
    service.spreadsheets().values().update(
        spreadsheetId=sheet_id,
        range="Listings!A1",
        valueInputOption="RAW",
        body={"values": [HEADERS]},
    ).execute()

    return sheet_id


def append_listings(creds, spreadsheet_id, scored_listings):
    """Append scored listings to the spreadsheet."""
    service = get_sheets_service(creds)
    rows = []
    for i, l in enumerate(scored_listings, 1):
        rows.append([
            i,
            l.get("score", 0),
            l.get("address", "N/A"),
            l.get("price", "N/A"),
            l.get("bedrooms", "N/A"),
            l.get("bathrooms", "N/A"),
            l.get("sqft", "N/A"),
            l.get("school_rating", "N/A"),
            l.get("walkability", "N/A"),
            l.get("url", ""),
        ])

    if rows:
        # Add date separator
        from datetime import date
        separator = [[f"--- {date.today().isoformat()} ---"] + [""] * (len(HEADERS) - 1)]
        service.spreadsheets().values().append(
            spreadsheetId=spreadsheet_id,
            range="Listings!A1",
            valueInputOption="RAW",
            body={"values": separator + rows},
        ).execute()

    return len(rows)

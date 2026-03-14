"""App configuration and default scoring weights."""

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/spreadsheets",
]

ZILLOW_SENDER = "noreply@zillow.com"

DEFAULT_WEIGHTS = {
    "price": 0.30,
    "walkability": 0.15,
    "school_rating": 0.20,
    "sqft": 0.10,
    "bedrooms": 0.10,
    "parking": 0.05,
    "distance": 0.10,
}

SPREADSHEET_NAME = "Zillow Scout Listings"

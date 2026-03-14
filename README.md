# Zillow Scout 🏠

A personal Zillow listing scorer that connects to your Gmail, filters Zillow notification emails, scores them based on your preferences, logs results to Google Sheets, and sends a daily ranked summary email.

## Features

- **Gmail Integration** — OAuth2 authentication to read Zillow notification emails
- **Smart Parsing** — Extracts price, beds, baths, sqft, and address from email HTML
- **Configurable Preferences** — Set budget, min bedrooms, sqft, school rating, parking requirements
- **Weighted Scoring** — Customizable weights for price, walkability, school district, sqft, bedrooms, parking, distance
- **Google Sheets Logging** — All scored listings logged to a spreadsheet with daily date separators
- **Daily Email Summary** — Ranked HTML email with your top listings
- **Deduplication** — SQLite tracking so you never see the same listing twice

## Setup

### 1. Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable these APIs:
   - Gmail API
   - Google Sheets API
   - Google Drive API
4. Create OAuth 2.0 credentials (Desktop application)
5. Download `credentials.json` to the project root

### 2. Install

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Preferences

```bash
python main.py --setup
```

This will ask for your budget, bedroom requirements, sqft, school rating, parking needs, and scoring weights.

### 4. Run

```bash
python main.py --run
```

On first run, a browser window will open for Google OAuth authorization.

### 5. Automate (Optional)

Add a daily cron job:

```bash
crontab -e
# Add this line (runs daily at 8am):
0 8 * * * cd /path/to/zillow-scout && venv/bin/python main.py --run
```

## Project Structure

```
├── main.py              # Entry point (--setup / --run)
├── auth.py              # Google OAuth2 flow
├── gmail_client.py      # Fetch & filter Zillow emails
├── parser.py            # Extract listing data from HTML
├── scorer.py            # Weighted scoring & ranking
├── sheets_client.py     # Google Sheets integration
├── notifier.py          # Daily summary email sender
├── preferences.py       # User preference CLI & storage
├── db.py                # SQLite deduplication
├── config.py            # App configuration & defaults
├── requirements.txt
└── .gitignore
```

## Scoring

Listings are scored 0-100 based on weighted criteria:

| Criteria       | Default Weight |
|---------------|---------------|
| Price          | 30%           |
| School Rating  | 20%           |
| Walkability    | 15%           |
| Square Footage | 10%           |
| Bedrooms       | 10%           |
| Distance       | 10%           |
| Parking        | 5%            |

Customize weights during `--setup` or edit `preferences.json` directly.

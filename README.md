# Zillow Scout

A personal Zillow listing scorer that connects to your Gmail, filters Zillow notification emails, and sends a daily ranked summary based on your preferences (budget, school rating, bedrooms, square footage, walkability, parking, etc.).

## Setup

1. Clone this repo
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up Gmail API credentials (see [Google's quickstart](https://developers.google.com/gmail/api/quickstart/python))
5. Place your `credentials.json` in the project root
6. Run:
   ```bash
   python main.py
   ```

## Features (Planned)

- Gmail OAuth2 authentication
- Parse Zillow notification emails
- User-configurable preferences (budget, beds, sqft, school rating, parking)
- Weighted scoring and ranking
- Daily email summary of top listings

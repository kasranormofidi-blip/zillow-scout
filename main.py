"""Zillow Scout - Main entry point."""
import argparse
from auth import get_credentials
from gmail_client import fetch_zillow_emails
from parser import parse_listings
from scorer import score_listings
from preferences import load_preferences, collect_preferences
from db import filter_new
from sheets_client import get_or_create_spreadsheet, append_listings
from notifier import send_summary


def run():
    print("🏠 Zillow Scout\n")
    creds = get_credentials()
    prefs = load_preferences()

    # Fetch emails
    print("Fetching Zillow emails...")
    emails = fetch_zillow_emails(creds)
    print(f"Found {len(emails)} Zillow emails.")

    # Parse listings
    all_listings = []
    for email in emails:
        all_listings.extend(parse_listings(email["html"]))
    print(f"Parsed {len(all_listings)} listings.")

    # Deduplicate
    new_listings = filter_new(all_listings)
    print(f"{len(new_listings)} new listings.")

    if not new_listings:
        print("No new listings today.")
        return

    # Score and rank
    ranked = score_listings(new_listings, prefs)
    print(f"Scored {len(ranked)} listings that meet your criteria.\n")

    for i, l in enumerate(ranked[:10], 1):
        print(f"  #{i} [Score: {l['score']}] {l.get('address', 'N/A')} - ${l.get('price', 'N/A'):,}")

    # Log to Google Sheets
    print("\nUpdating Google Sheet...")
    sheet_id = get_or_create_spreadsheet(creds)
    count = append_listings(creds, sheet_id, ranked)
    print(f"Added {count} listings to sheet.")

    # Send summary email
    print("Sending daily summary...")
    # Uses the authenticated user's own email
    profile = creds.token  # email comes from the OAuth profile
    send_summary(creds, "me", ranked)

    print("\n✅ Done!")


def main():
    parser = argparse.ArgumentParser(description="Zillow Scout - Smart listing scorer")
    parser.add_argument("--setup", action="store_true", help="Set up preferences")
    parser.add_argument("--run", action="store_true", help="Run the daily scan")
    args = parser.parse_args()

    if args.setup:
        collect_preferences()
    elif args.run:
        run()
    else:
        parser.print_help()
        print("\nQuick start:")
        print("  python main.py --setup    # Configure your preferences")
        print("  python main.py --run      # Run the daily scan")


if __name__ == "__main__":
    main()

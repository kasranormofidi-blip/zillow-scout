"""Parse Zillow email HTML to extract listing data."""
import re
from bs4 import BeautifulSoup


def parse_listings(html):
    """Extract listing details from a Zillow notification email."""
    soup = BeautifulSoup(html, "html.parser")
    listings = []

    # Zillow emails typically contain listing cards with links
    for link in soup.find_all("a", href=re.compile(r"zillow\.com/homedetails")):
        listing = _extract_listing_from_card(link)
        if listing:
            listings.append(listing)
    return listings


def _extract_listing_from_card(link_tag):
    """Extract data from a single listing card element."""
    url = link_tag.get("href", "")
    # Clean tracking params
    url = re.split(r"[?&]utm", url)[0]

    # Walk up to find the container with price/details text
    container = link_tag.parent
    for _ in range(5):
        if container.parent:
            container = container.parent
        else:
            break

    text = container.get_text(" ", strip=True)

    price = _extract_price(text)
    beds = _extract_number(text, r"(\d+)\s*(?:bd|bed|br)")
    baths = _extract_number(text, r"(\d+)\s*(?:ba|bath)")
    sqft = _extract_number(text, r"([\d,]+)\s*(?:sqft|sq\s*ft)")
    address = _extract_address(text)

    if not url:
        return None

    return {
        "url": url,
        "address": address,
        "price": price,
        "bedrooms": beds,
        "bathrooms": baths,
        "sqft": int(sqft.replace(",", "")) if sqft else None,
    }


def _extract_price(text):
    match = re.search(r"\$\s*([\d,]+)", text)
    return int(match.group(1).replace(",", "")) if match else None


def _extract_number(text, pattern):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1) if match else None


def _extract_address(text):
    match = re.search(r"\d+\s+[\w\s]+(?:St|Ave|Blvd|Dr|Rd|Ln|Ct|Way|Pl)", text)
    return match.group(0).strip() if match else None

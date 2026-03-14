"""Score and rank listings based on user preferences."""


def score_listings(listings, prefs):
    """Score each listing and return sorted by score descending."""
    weights = prefs.get("weights", {})
    scored = []
    for listing in listings:
        if not _meets_minimum(listing, prefs):
            continue
        score = _calculate_score(listing, prefs, weights)
        listing["score"] = round(score, 2)
        scored.append(listing)
    return sorted(scored, key=lambda x: x["score"], reverse=True)


def _meets_minimum(listing, prefs):
    """Check if listing meets hard filters."""
    price = listing.get("price")
    if price and price > prefs.get("max_budget", float("inf")):
        return False
    beds = listing.get("bedrooms")
    if beds and int(beds) < prefs.get("min_bedrooms", 0):
        return False
    sqft = listing.get("sqft")
    if sqft and sqft < prefs.get("min_sqft", 0):
        return False
    return True


def _calculate_score(listing, prefs, weights):
    """Weighted score from 0-100."""
    score = 0.0

    # Price score: closer to 0 = better, max at budget
    price = listing.get("price")
    budget = prefs.get("max_budget", 500000)
    if price and budget:
        score += weights.get("price", 0) * max(0, (1 - price / budget)) * 100

    # Sqft score: ratio to minimum
    sqft = listing.get("sqft")
    min_sqft = prefs.get("min_sqft", 1500)
    if sqft and min_sqft:
        score += weights.get("sqft", 0) * min(sqft / min_sqft, 2.0) * 50

    # Bedrooms score
    beds = listing.get("bedrooms")
    min_beds = prefs.get("min_bedrooms", 3)
    if beds:
        score += weights.get("bedrooms", 0) * min(int(beds) / min_beds, 2.0) * 50

    # School rating (if enriched)
    school = listing.get("school_rating")
    if school:
        score += weights.get("school_rating", 0) * (school / 10) * 100

    # Walkability (if enriched)
    walk = listing.get("walkability")
    if walk:
        score += weights.get("walkability", 0) * (walk / 100) * 100

    # Parking
    has_parking = listing.get("parking")
    if has_parking:
        score += weights.get("parking", 0) * 100

    return score

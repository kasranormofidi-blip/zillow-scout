"""User preferences input and storage."""
import json
import os

PREFS_PATH = "preferences.json"

DEFAULT_PREFS = {
    "max_budget": 500000,
    "min_bedrooms": 3,
    "min_sqft": 1500,
    "min_school_rating": 7,
    "parking_required": True,
    "weights": {
        "price": 0.30,
        "walkability": 0.15,
        "school_rating": 0.20,
        "sqft": 0.10,
        "bedrooms": 0.10,
        "parking": 0.05,
        "distance": 0.10,
    },
}


def load_preferences():
    """Load preferences from file or return defaults."""
    if os.path.exists(PREFS_PATH):
        with open(PREFS_PATH) as f:
            return json.load(f)
    return DEFAULT_PREFS.copy()


def save_preferences(prefs):
    with open(PREFS_PATH, "w") as f:
        json.dump(prefs, f, indent=2)


def collect_preferences():
    """Interactive CLI to collect user preferences."""
    print("\n--- Zillow Scout Preferences ---\n")
    prefs = DEFAULT_PREFS.copy()

    prefs["max_budget"] = _ask_int("Max budget ($)", prefs["max_budget"])
    prefs["min_bedrooms"] = _ask_int("Min bedrooms", prefs["min_bedrooms"])
    prefs["min_sqft"] = _ask_int("Min square footage", prefs["min_sqft"])
    prefs["min_school_rating"] = _ask_int("Min school rating (1-10)", prefs["min_school_rating"])
    prefs["parking_required"] = _ask_bool("Parking required?", prefs["parking_required"])

    if _ask_bool("Customize scoring weights?", False):
        w = prefs["weights"]
        for key in w:
            w[key] = _ask_float(f"  Weight for {key}", w[key])
        # Normalize
        total = sum(w.values())
        if total > 0:
            prefs["weights"] = {k: round(v / total, 2) for k, v in w.items()}

    save_preferences(prefs)
    print(f"\nPreferences saved to {PREFS_PATH}")
    return prefs


def _ask_int(prompt, default):
    val = input(f"{prompt} [{default}]: ").strip()
    return int(val) if val else default


def _ask_float(prompt, default):
    val = input(f"{prompt} [{default}]: ").strip()
    return float(val) if val else default


def _ask_bool(prompt, default):
    d = "Y/n" if default else "y/N"
    val = input(f"{prompt} [{d}]: ").strip().lower()
    if not val:
        return default
    return val in ("y", "yes")

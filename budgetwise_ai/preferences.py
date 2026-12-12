"""Saving/loading user preferences as JSON."""
import json
from .models import UserPreferences

def save_preferences(preferences, path):
    data = {"budget": preferences.budget,
            "favourite_categories": preferences.favourite_categories,
            "needs": preferences.needs, "min_rating": preferences.min_rating,
            "brands": preferences.brands}
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)

def load_preferences(path):
    with open(path, encoding="utf-8") as fh:
        return UserPreferences(**json.load(fh))

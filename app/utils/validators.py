import re
from app.extensions import db
from app.models import Book, User, Rating

def required_text(data, key, max_length):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} is required")
    value = value.strip()
    if len(value) > max_length: raise ValueError(f"{key} must be at most {max_length} characters")
    return value

def validate_book(data, partial=False):
    allowed = {"title":250,"author":200,"genre":100,"description":10000,"publisher":200,"isbn":20}
    result = {}
    for key, limit in allowed.items():
        if key in data: result[key] = required_text(data, key, limit) if key != "description" else str(data[key]).strip()
        elif not partial and key in {"title","author","genre"}: result[key] = required_text(data, key, limit)
    if "published_year" in data:
        year = data["published_year"]
        if year is not None and (not isinstance(year, int) or year < 0 or year > 2100): raise ValueError("published_year must be a valid year")
        result["published_year"] = year
    return result

def validate_rating(data):
    try: value = float(data["rating"])
    except (KeyError, TypeError, ValueError): raise ValueError("rating must be a number from 1 to 5")
    if not 1 <= value <= 5: raise ValueError("rating must be between 1 and 5")
    if value * 2 != int(value * 2): raise ValueError("rating must use increments of 0.5")
    return value

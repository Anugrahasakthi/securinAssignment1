import json
from flask import Flask
from models import Recipe, db
from db import init_db

# Create Flask app
app = Flask(__name__)
init_db(app)

# Load data into DB
with app.app_context():
    with open("US_recipes.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    for item in data.values():   # since JSON is a dict with "0","1","2",...
        recipe = Recipe(
            cuisine=item.get("cuisine"),
            title=item.get("title"),
            rating=None if (isinstance(item.get("rating"), str) and item["rating"] == "NaN") else item.get("rating"),
            prep_time=None if str(item.get("prep_time")).lower() == "nan" else item.get("prep_time"),
            cook_time=None if str(item.get("cook_time")).lower() == "nan" else item.get("cook_time"),
            total_time=None if str(item.get("total_time")).lower() == "nan" else item.get("total_time"),
            description=item.get("description"),
            nutrients=item.get("nutrients"),
            serves=item.get("serves")
        )
        db.session.add(recipe)

    db.session.commit()
    print(f"✅ Data loaded successfully! Inserted {len(data)} recipes.")

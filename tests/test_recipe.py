import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from recipe_ai import export_recipe_to_markdown

def test_export_recipe_to_markdown():
    recipe = {
        "title": "Super Simple Pancakes",
        "servings": 2,
        "ingredients": [
            {"name": "Flour", "amount": 100.0, "unit": "grams"},
            {"name": "Milk", "amount": 150.0, "unit": "ml"}
        ],
        "instructions": [
            "Mix ingredients together.",
            "Cook on a hot pan."
        ]
    }
    
    md = export_recipe_to_markdown(recipe)
    
    assert "# 🍳 Super Simple Pancakes" in md
    assert "- [ ] 100.0 grams Flour" in md
    assert "1. Mix ingredients together." in md

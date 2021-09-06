"""
Day 045 - AI Recipe Extractor
src/recipe_ai.py

Parses recipes using Pydantic validation structures, handles scaling/conversions, and runs Click CLI.
"""

import os
import sys
import json
from pathlib import Path
import click
import openai
from pydantic import BaseModel, Field
from dotenv import load_dotenv

from .html_cleaner import clean_recipe_html

load_dotenv()

# Pydantic validation schema
class Ingredient(BaseModel):
    name: str = Field(description="Name of the ingredient")
    amount: float = Field(description="Numeric quantity value")
    unit: str = Field(description="Unit of measurement (e.g. grams, cups, ml, tsp, piece)")

class RecipeSchema(BaseModel):
    title: str = Field(description="Name of the recipe")
    servings: int = Field(description="Original servings count")
    ingredients: list[Ingredient] = Field(description="List of ingredients")
    instructions: list[str] = Field(description="Step by step preparation steps")

def extract_and_format_recipe(clean_text: str, target_servings: int = None, to_metric: bool = False) -> dict:
    """Uses OpenAI to extract structured recipe data, handling scaling/conversions if requested."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    # Cap token size
    clean_text = clean_text[:12000]
    
    conversion_prompt = ""
    if to_metric:
        conversion_prompt = "Convert all Imperial measurements (cups, ounces, Fahrenheit) to Metric (grams, ml, Celsius).\n"
        
    scaling_prompt = ""
    if target_servings:
        scaling_prompt = f"Scale the recipe ingredient amounts mathematically to serve exactly {target_servings} people.\n"
        
    system_prompt = (
        "You are an expert Chef and Data Engineer. Parse the provided cooking blog text.\n"
        "Ignore all anecdotal stories, ads, and intro comments. Surgically extract the recipe details.\n"
        f"{conversion_prompt}"
        f"{scaling_prompt}"
        "Return a JSON object matching the Pydantic schema details: title, servings, ingredients, instructions."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": clean_text}
            ],
            temperature=0.0, # Strict deterministic response
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"❌ OpenAI Recipe extraction failed: {e}")
        sys.exit(1)

def export_recipe_to_markdown(recipe: dict) -> str:
    """Formats the recipe dict into a clean Markdown checklist format."""
    lines = []
    lines.append(f"# 🍳 {recipe.get('title', 'Recipe')}\n")
    lines.append(f"**Servings:** {recipe.get('servings', 'N/A')}\n")
    
    lines.append("## 🛒 Ingredients")
    for ing in recipe.get("ingredients", []):
        lines.append(f"- [ ] {ing.get('amount')} {ing.get('unit')} {ing.get('name')}")
        
    lines.append("\n## 📝 Instructions")
    for idx, step in enumerate(recipe.get("instructions", []), 1):
        lines.append(f"{idx}. {step}")
        
    return "\n".join(lines)

@click.command()
@click.argument("url")
@click.option("--servings", "-s", type=int, help="Target servings scale count.")
@click.option("--metric", "-m", is_flag=True, help="Convert units to metric (grams/ml/Celsius).")
@click.option("--output", "-o", type=click.Path(), default="recipe.md", help="Output file path.")
def main(url, servings, metric, output):
    """AI Recipe Extractor - Extracts clean, scaled recipes from messy food blogs."""
    click.echo("🕷️ Scraping and cleaning food blog page...")
    cleaned_text = clean_recipe_html(url)
    
    if not cleaned_text:
        click.secho("❌ Scraped content was empty or could not be loaded.", fg="red")
        sys.exit(1)
        
    click.echo("🧠 Extracting recipe structure via AI (Strict details only)...")
    recipe = extract_and_format_recipe(cleaned_text, servings, metric)
    
    # Save md
    md_content = export_recipe_to_markdown(recipe)
    out_path = Path(output)
    out_path.write_text(md_content, encoding="utf-8")
    
    click.echo("\n" + "="*50)
    click.echo(md_content)
    click.echo("="*50)
    click.secho(f"\n🎉 Clean recipe successfully saved to: {out_path}", fg="green")

if __name__ == "__main__":
    main()

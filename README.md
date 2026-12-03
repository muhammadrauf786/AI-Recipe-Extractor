# AI Recipe Extractor

Skips the life story, gives you the recipe.

## What it does

- Given a food blog URL, scrapes the page and uses an LLM to surgically extract just the **Ingredients, Measurements, and Instructions**
- Ignores all anecdotal text and formats the result into a clean, printable Markdown or JSON file

## Features

- **Surgical extraction:** Only the culinary instructions — no blog storytelling
- **Unit conversion (optional):** Converts Imperial measurements (Cups/Ounces) to Metric (Grams/ML) during extraction
- **Portion scaling:** Pass `--servings 4` and the LLM mathematically scales the ingredient amounts
- **Markdown export:** Generates a formatted `recipe.md` with checkboxes for ingredients

## Tech Stack

- Python 3.9+ with strict Pydantic parsing
- `click` for the command-line interface
- `python-dotenv`, `openai`, `beautifulsoup4`, `requests`, `pydantic`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Run the extractor with a food blog URL — the clean recipe is exported as Markdown or JSON

## License

MIT — see the LICENSE file.

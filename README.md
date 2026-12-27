# AI Recipe Extractor: Food Blog to Checklist Sketch, Honest Limits

A small Python sketch that scrapes a food blog page, strips layout tags, asks a language model at temperature 0.0 to extract title, servings, ingredients and instructions as JSON, optionally prompts for metric conversion and portion scaling, and saves a Markdown checklist.

Write-up with honest limits: https://muhammadrauf.com/ai-recipe-extractor-skip-the-story/

## Honest scope

- Credit: scripts, styles, navigation, footer, header, aside, forms and iframes stripped, ten second fetch timeout, non 200 and empty scrape stop the run, missing model key and provider failure exit honestly, JSON mode at temperature 0.0.
- The exact recipe is deleted first. Structured recipe data in script tags is decomposed unread, page structure is flattened to one spaced paragraph, comments and related recipes stay in.
- Only the first 12,000 characters reach the model, verified with the recipe at the end of a 20,000 character page. No recipe card detection, chunking or truncation warning, and the prompt never asks for refusal or quoted source lines.
- Strict parsing is decorative. The validation schema is defined and never applied, raw JSON is returned. Negative servings, a word amount, a numeric unit and an extra field were accepted verbatim, verified. Missing ingredient fields print None None None, string instructions become one letter steps, string ingredients crash the exporter, title newline injects a heading, all verified.
- Scaling and metric conversion are prompt sentences, not arithmetic. Minus four servings reached the prompt, zero servings silently dropped scaling, both verified. No density table, original amounts discarded, servings field can disagree with scaled amounts, no prep or cook times, yield text, author or source address saved.
- Fetch trust: spoofed old browser user agent, no robots, content type, size or private address checks, no JavaScript rendering, page text unfenced. Output folder never created, overwrite silent, JSON export promised but Markdown only. The single test import fails as committed on the relative import, verified. Licence was empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Recipe-Extractor.git
cd AI-Recipe-Extractor
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.recipe_ai "https://foodblog.example/pasta" --servings 4 --metric --output recipe.md
```

## Testing

Checked 28 December 2026. All three Python files compile. Behaviour verified by direct execution with stubbed dependencies covering truncation, minus four and zero servings, unvalidated reply acceptance, exporter None fields, one letter steps, ingredient string crash, title injection and failing test import. Existing test suite not run, pytest and runtime libraries not installed. No live food blog or model call made.

## Build order

1. Structured recipe data first, model only as fallback.
2. Keep structure, locate recipe card, warn on truncation.
3. Apply validation, widen amounts to fractions, ranges and notes.
4. Deterministic scaling and conversion with density table, originals visible.
5. Refuse non positive servings, fence page text, quoted source lines.
6. Save source and author, create output folder, real JSON export.
7. Fix test import, add fixtures.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep deterministic extraction, validation and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).

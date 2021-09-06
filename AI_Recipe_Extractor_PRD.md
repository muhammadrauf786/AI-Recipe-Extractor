# Product Requirements Document (PRD)

**Project Title:** Day 045 - AI Recipe Extractor
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** Home Cooks, Food Bloggers, Meal Planners.

## 1. Executive Summary & Objective
The "AI Recipe Extractor" solves the classic internet problem: having to scroll through 3,000 words of a blogger's life story just to find the recipe. Given a food blog URL, this script scrapes the page, uses an LLM to surgically extract just the Ingredients, Measurements, and Instructions, and formats them into a clean, printable Markdown or JSON file.

## 2. Core Features & Capabilities
- **Surgical Extraction:** LLM ignores all anecdotal text and extracts purely the culinary instructions.
- **Unit Conversion (Optional):** Can automatically convert Imperial measurements (Cups/Ounces) to Metric (Grams/ML) during the LLM extraction phase.
- **Portion Scaling:** Allows passing a `--servings 4` flag, prompting the LLM to mathematically scale the ingredient amounts.
- **Markdown Export:** Generates a beautifully formatted `recipe.md` with checkboxes for ingredients.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Procedural script with strict Pydantic parsing.
- **Argument Parsing:** `click`.
- **Dependencies:** `python-dotenv`, `openai`, `beautifulsoup4`, `requests`, `pydantic`.

### 3.1 Required Directory Structure
```text
Day_045_AI_Recipe_Extractor/
├── Day_045_AI_Recipe_Extractor_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── html_cleaner.py
│   └── recipe_ai.py
└── tests/
    ├── __init__.py
    └── test_recipe.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Lifestyle/Utility" style. Very visual, showcasing a messy blog post transformed into a clean markdown checklist.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Recipe Extractor`.
  - **Commit 2:** Message: `Add bs4 parsing and text cleanup`.
  - **Commit 3:** Message: `Add LLM extraction with Pydantic for structured JSON`.
  - **Commit 4:** Message: `Add metric conversion and portion scaling features`.

## 5. Security & Edge Cases
- **Token Limits:** Food blogs can be incredibly long. Strip out all `<script>`, `<style>`, and `<img>` tags before processing.
- **Hallucinated Ingredients:** Ensure the LLM uses a `temperature=0.0` or `0.1` to prevent it from hallucinating ingredients that weren't in the original text.

# Project: erste_interview

Purpose: starter for a hands-on interview round. A small AI app that takes a file
(CSV or PDF), asks Claude about it and shows a result the user can check.
Current task 1: a 7-slide usage review for management, built from the task CSVs (D7).

Stack: Python 3.12, Streamlit, Anthropic API, pandas, pypdf, pytest.

## Commands (PowerShell)
- Activate: .venv\Scripts\Activate.ps1
- Install: pip install -r requirements.txt
- Run: python build_deck.py   (writes output/ai_usage_review.pptx)
- Test: python -m pytest -q

## Working rules
- Plan first and wait for approval before editing.
- Never change existing features, seeds, metrics or decisions unless asked.
- Before changing anything, read FEATURES.md, DECISIONS.md and TESTS.md.
- After a change, run the tests, then update those three files.
- Before saying a task is done, say what you did not verify.
- Ask before adding a new dependency.

## Code and data rules
- Read the API key from the environment variable ANTHROPIC_API_KEY (load .env with python-dotenv: load_dotenv()). Never print it or write it into code or tracked files.
- Model name lives in one constant (MODEL). Check the current Anthropic docs before setting it.
- Do not set sampling options such as temperature unless needed.
- Use only the data in the input. If something is missing, say "not in data". Never invent figures.
- Never use real customer or confidential data.
- Keep functions small, with a short docstring. Plain language, no unexplained jargon.

Prompt templates: prompt_templates_round2.md

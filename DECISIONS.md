# Decisions

Never delete a decision; mark it "superseded by D#".

| # | decision | reason | evidence |
|---|----------|--------|----------|
| D1 | Python, Streamlit, Anthropic API | Fast to build a demo | prompt_templates_round2.md, sections 1 and 3 |
| D2 | API key only from ANTHROPIC_API_KEY; .env is ignored by git | Keys must not leak | prompt_templates_round2.md, rule 1 |
| D3 | Only made-up sample data | No customer or confidential data in AI tools | prompt_templates_round2.md, rule 2 |
| D4 | Tests use a fake client | Run without internet or key | prompt_templates_round2.md, section 9 |
| D5 | Generic file-in, answer-out starter | Interview task not yet known | Decided at setup, 2026-12-10 |
| D6 | Load .env with python-dotenv | Works from any terminal; Python does not read .env itself | Requested 2026-12-10 |
| D7 | Deliverable is a 6-slide deck (PPTX and PDF), not an interactive app; supersedes D5 | Upper management meeting needs more findings than the current chart | Stakeholder answer, relayed by the candidate, 2026-12-10 |
| D8 | Use only the provided data; follow-up is named as a team role | No workflow owners in the data | Candidate's choice |
| D9 | No user IDs on slides | IDs only in drill-down; the deck has none | Candidate's choice |
| D10 | Figures computed in code with python-pptx, no AI calls at runtime | Reproducible numbers | build_deck.py |
| D11 | Add slide 7 on existing usage; deck now has 7 slides | Show the usage that did not change | Candidate's request |

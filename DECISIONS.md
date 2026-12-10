# Decisions

Never delete a decision; mark it "superseded by D#".

| # | decision | reason | evidence |
|---|----------|--------|----------|
| D1 | Python, Streamlit, Anthropic API | Fast to build a demo | prompt_templates_round2.md, sections 1 and 3 |
| D2 | API key only from ANTHROPIC_API_KEY; .env is ignored by git | Keys must not leak | prompt_templates_round2.md, rule 1 |
| D3 | Only made-up sample data | No customer or confidential data in AI tools | prompt_templates_round2.md, rule 2 |
| D4 | Tests use a fake client | Run without internet or key | prompt_templates_round2.md, section 9 |
| D5 | Generic file-in, answer-out starter | Interview task not yet known | Decided at setup, 2026-12-10 |

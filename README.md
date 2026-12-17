# Assignment 1: Data to report

## 1. What this repository is
The assignment: from a weekly credits chart, 52,070 request events (6 July to 27 September 2026) and a license list, help workspace leads decide what deserves a closer look and who should follow up. The deliverable is a 7-slide management deck (PPTX and PDF) in `output/`. The work took 35 minutes in total, including about 10 minutes of reading the instructions and data before the Claude Code session. The data was dummy data that I was allowed to upload to AI tools.

## 2. What is in the repository

| File or folder | What it is | Session part |
| --- | --- | --- |
| `HOW_I_WORKED.md` | My notes on how I worked and the limits I know about | Interview task |
| `interview_session-raw.txt` | Session export, interview task only (310 lines) | Interview task |
| `pre_session-raw.txt` | Export of the whole session (608 lines): setup is lines 1-260, interview task 261-571, commit and push 573-608 | Setup and interview task |
| `session-raw.txt` | Identical copy of `pre_session-raw.txt` | Setup and interview task |
| `output/` | The deliverable: `ai_usage_review.pptx` and `.pdf` | Interview task |
| `build_deck.py` | Computes all figures from the CSV files, builds the deck | Interview task |
| `tests/` | `test_deck.py` (key figures) and `test_setup.py` (trivial) | Interview task; setup |
| `CLAUDE.md`, `DECISIONS.md`, `FEATURES.md`, `TESTS.md` | Project rules and logs of decisions, features, tests | Created in setup, updated in the task |
| `prompt_templates_round2.md` | My prompt templates, prepared before | Setup |
| `samples/` | Made-up invoice files, not used in the task | Setup |
| `requirements.txt`, `.gitignore`, `.gitattributes` | Dependencies, git settings | Setup, updated in the task |

Not in the repository: the interviewers' task files, `.env`, `.venv`.

## 3. How to read the session history
Start with `HOW_I_WORKED.md`, then open `interview_session-raw.txt` and follow the line numbers. The export does not show the raw output of commands (collapsed as "Ran 1 shell command"), only Claude's summaries.

## 4. What the session shows
Line numbers refer to `interview_session-raw.txt`.

**Use of the tool**
- I asked Claude to ask before building and to use the logging files (51-52): "ask me questions about anything unclear or not defined and use the framework defined". It answered with questions (65-66): "Before I write anything, I need your decisions on four points the assignment leaves open."
- After the build, tests ran and the logs were updated (139-140): "Tests pass, and DECISIONS.md, FEATURES.md and TESTS.md are updated."

**Critical thinking**
- I took the format question to the interviewer and changed the deliverable (71-72): "I asked the stakeholder(the interviewer as I should) we want to have 5 to 6 slides". I also set a data-only rule (79-80): "we use the data we have only don't invent anything".
- I asked for a proof check (148). Claude recomputed with separate code (150-151): "recompute everything from the raw CSVs with separate code that doesn't reuse the deck script". It then listed what a reader could question (180), for example (186): "the arithmetic is right, but it's a projection."

**Problem solving**
- I asked how many workflows exist and why the chart shows two (193-194). Answer (198-199): "There are 10 workflows, and they account for only 12% of credits."
- I asked whether other model changes raised credits (235). Answer (239): "No. WF-118 is the only model change I found that raised credits." Claude named a limit (260-261): "a few individual users switching in opposite directions could cancel out and not show."

**Preparation under time pressure**
- Time limits set by me (75, 299-300): "I need a first prototype in less than 5 min." and "add one last slide about the existing usage as last slide. generate in 1 min".
- Claude gave one-sentence talking points (228-229): "There are ten workflows. I highlighted the two that changed."

**What was checked, and by whom:** the proof check was done by Claude at my request, on the 6-slide version (155-156). The columns added to slide 5 and the new slide 7 (283-310) came after it, and the export shows no separate check of them. I have not yet checked the data myself.

## 5. Limits and what I would do with more time
From `HOW_I_WORKED.md`:
- With 30+ minutes I would check the data myself in Excel: row count and total against the CSV files, date range, duplicates and empty cells, whether every event matches a licence, weekly totals as a pivot against the PNG chart, and that all files and columns were used (lines 26-33).
- Claude has no good sense of time, so I kept the time box myself (lines 19 and 37). I would also run checks outside the same session (line 39).
- Open points, not fixed in the 35 minutes (lines 45-53, 57): "1.36M a year" is a projection; Knowledge Enablement +131% mixes the new workflow with the model change; Service Operations +124% comes from the one-off peak; "All teams +29%" includes it too; "unused licences" means no request in 12 weeks; chart numbers use a different thousands format than the text; "All other usage" on slide 2 could be read as "no other workflows".

## 6. How to run or check
```
pip install -r requirements.txt
python -m pytest -q      # test_deck.py needs the task data folder next to the script
python build_deck.py     # writes output/ai_usage_review.pptx; needs the same data folder
```

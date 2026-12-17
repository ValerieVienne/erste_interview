# How I worked on Assignment 1 (Data to report)

**Time:** 35 minutes in total. I spent about 10 of them reading the instructions and the data carefully before I opened Claude Code.
**Result:** a 7-slide management deck (PPTX and PDF) with the findings, checked against the raw CSV files.
Line numbers refer to the interview part of the session export (`interview_session-raw.txt`).

## 1. Before I started

- I read the task and the files myself first, so I could judge what Claude Code proposed.
- The project already had a `CLAUDE.md` with a framework that logs decisions, features and tests (`DECISIONS.md`, `FEATURES.md`, `TESTS.md`). I asked Claude to use it (line 51 to 54).

## 2. What I did during the session

| What I did | Why | Lines |
| --- | --- | --- |
| Stopped Claude from building and asked it to ask me questions about anything unclear, and to log the decisions | Decisions are written down instead of guessed | 51-54, 65-67 |
| Went back to the stakeholder and changed the format: 5 to 6 slides for upper management with more findings, instead of an interactive report | The chart alone did not give management enough to decide on | 71-77 |
| Set the rule "use only the data we have, don't invent anything" | No made-up owners or reasons for the changes | 78-80 |
| Set a time limit: first prototype in 5 minutes, last slide in 1 minute | I had 35 minutes in total but already spent time before starting the Claude code session. Moreover Claude doesn't always has a good "sense of time" | 83-84, 298-300 |
| Asked Claude to proof check every figure on the slides. It recalculated them with separate code from the raw CSV files | Numbers in a management deck must be right | 148-157 |
| Asked questions to understand the results well enough to explain them: how many workflows exist, why only two are shown, whether other model changes raised credits, when the increase started | I need to be able to defend every statement myself | 193-196, 235, 263-264 |
| Added what the audience needs: user IDs and licences per team, and a final slide about the existing everyday usage | The two findings only make sense next to the normal baseline | 283-285, 298-300 |

## 3. What I would do with more time (at least 30 minutes)

Check the data myself in Excel, to make sure the data quality is right and that the analysis uses all the data given:
- Row count (52,070) and total (2,739,725 credits) against the CSV files.
- The date range: 12 complete weeks, 6 July to 27 September 2026.
- Duplicates, empty cells and unusual values.
- Whether every request event matches a licence.
- That "no workflow" rows are treated as the data dictionary says.
- Weekly totals as a pivot table, compared with the PNG chart.
- That all given files and columns were used in the analysis if essential and relevant.

## 4. Limits I know about

**Time.** Claude's sense of time is not reliable. Its plan says "about 20 minutes" (line 31), which is an estimate, not a measurement. I set the scope and the time box myself, with "5 min" and "generate in 1 min" (lines 83-84 and 298-300).

**Testing.** The checks in the session were run by Claude inside the same Claude Code session. A first data quality check should also run in separate test scripts, or manually in Excel (see section 3).

**Findings from my questions.** I found these limits by asking questions during the session. Each one comes from the data and from Claude's answers, with the line in the session export.

| My question | What it showed | Lines |
| --- | --- | --- |
| Proof check of all figures | The "1.36M a year" on slide 4 is a projection of the current weekly increase over 52 weeks, not a measured figure. | 131-133, 186 |
| Proof check of all figures | Knowledge Enablement +131% mixes the new workflow with the model change, because the first 4 weeks contain only one week of WF-118. | 181-183 |
| Proof check of all figures | Service Operations +124% comes from the one-off peak. Without WF-027 the team is at -2%. | 183-184 |
| Proof check of all figures | "Unused licences" means no recorded request in the 12 weeks. | 185 |
| Proof check of all figures | Charts show numbers like 13 052 and the text shows 13,052. The cause is not confirmed. | 187-188 |
| How many workflows are there, and why only 2 on the graph? | There are 10 workflows. 88% of credits have no workflow attached. The other 8 workflows are inside "All other usage", which could read as "no other workflows exist". | 198-200, 221-233 |
| Are there other model changes that raise credits? | Claude compared group totals only, so a few users moving in opposite directions could cancel out. | 260-261 |
| When did the increase happen? | The data shows when the model changed (7 September), but not who changed it or why. | 266-267, 277-278 |
| Users and licences per team | "All teams +29%" includes the one-off WF-027 week, so it is not ongoing growth. The footnote only mentions Service Operations. | 293-296 |

In general: the data shows what changed, not why or whether it was intended (lines 28-29).

Within the 35 minutes I did not ask Claude to apply these fixes. Claude offered them (lines 190-192, 231-233, 280-282) and flagged the projection (lines 131-137). I used the remaining time for the licences and user IDs per team and for the final slide on existing usage. With more time I would fix these points first.
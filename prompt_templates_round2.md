# Prompt templates for the hands-on round
Claude Code, Cowork or chat, with the Anthropic API and Claude models

Keep this file in your interview folder, together with a sample CSV and a sample PDF.
Every template has two versions. **Minimal** is for when time is short. **Improved** adds prompt-engineering techniques. Fill in the [brackets].

---

## 0. Before you start

**Rules for every task**
1. Never put your API key in a prompt, in code or in git. Use the environment variable `ANTHROPIC_API_KEY` and add `.env` to `.gitignore`.
2. Never paste real customer or confidential data into any AI tool. If the data looks real, ask first: "May I upload this to my tool?"
3. Check the model name in the current Anthropic docs before you code. Do not trust a name from memory. Put it in one constant, e.g. `MODEL = "..."`.
4. Do not set sampling options such as `temperature` unless you need them. Some models only accept their default (you hit this with OpenAI).
5. Always check the output against the source, and say so out loud.

**The techniques used in the improved versions (cheat sheet)**

| Tag | Technique | One line |
| --- | --- | --- |
| ROLE | Give a role | "You are a senior data engineer at a bank." |
| CONTEXT | Say who it is for and why | The goal changes the answer. |
| XML | Separate parts with tags | `<task>`, `<data>`, `<rules>`, `<format>`. Claude follows tagged structure well. |
| EXAMPLES | Show 1 to 3 examples | One good example beats a paragraph of description. |
| PLAN | Plan before doing | "First give me a plan. Wait for my OK." (In Claude Code: plan mode.) |
| ASK | Let it ask questions | "Ask up to 3 questions before you start." |
| THINK | Reasoning before the answer | "Think through the edge cases first, then answer." |
| FORMAT | Fix the output shape | Table, JSON schema, word limit. |
| CONSTRAINTS | Say what not to do | "Do not invent data. Write NOT FOUND." |
| VERIFY | Make it check itself | "Run the tests. List what you could not verify." |
| SMALL | Small steps | One feature per prompt, commit after each. |

---

## 1. Project kickoff: scope the idea

**Minimal**
```
I want to build [one sentence]. Propose a simple plan with steps, tools and risks.
```

**Improved** (ROLE, CONTEXT, ASK, PLAN, FORMAT, CONSTRAINTS)
```
You are a senior AI engineer helping me scope a small project for a bank.

<goal>[what the user gets, who uses it, why it matters]</goal>
<constraints>
- Finished in [time].
- Python, Streamlit, Anthropic API. No real customer data.
- Keep it as simple as possible.
</constraints>

First ask me up to 3 questions that would change your plan. Wait for my answers.
Then give me:
1. A plan in at most 6 steps, each with a clear "done when".
2. The thinnest first version I can show in 30 minutes.
3. The 3 biggest risks (data, wrong answers, privacy) and how I will check each one.
Do not write code yet.
```

---

## 2. CLAUDE.md starter (project memory for Claude Code)

Put this file in the project root. Claude Code reads it at the start of every session.

**Minimal**
```
# Project
[One sentence about what this is.]
Run: [command]. Test: [command].
Never commit .env or API keys.
```

**Improved** (CONTEXT, CONSTRAINTS, VERIFY)
```
# Project: [name]
Purpose: [what it does, who uses it].

## Commands
- Install: pip install -r requirements.txt
- Run: streamlit run app.py
- Test: pytest -q

## Rules
- Read the API key from the environment variable ANTHROPIC_API_KEY. Never print it, never write it into files.
- Model name lives in one constant (MODEL) at the top of the file.
- Use only the data in the input. If something is missing, say "not in data". Do not invent figures.
- Keep functions small and add a short docstring.
- Before you say a task is done: run the tests and tell me what you did not verify.

## Style
- Plain language in comments and answers. No unexplained jargon.
- Ask me before adding a new dependency.
```

---

## 3. Build a small app from a spec

**Minimal**
```
Build a small Streamlit app that [does X]. Use Python and the Anthropic API.
```

**Improved** (PLAN, SMALL, CONSTRAINTS, VERIFY)
```
Read CLAUDE.md first.

<task>
Build version 1 of [app]: [input] goes in, [output] comes out.
</task>
<requirements>
- Single file app.py, Streamlit UI.
- One function call_model(prompt) that wraps the Anthropic API.
- Show a clear error message if the API call fails.
</requirements>
<out_of_scope>Login, database, charts, anything not listed above.</out_of_scope>

Plan first: list the files and functions you will create and wait for my OK.
After my OK: build only this version, run it once with sample input, and show me the result.
Then list 3 things that could go wrong with this version.
```

---

## 4. Add a Claude API call (Python)

**Minimal**
```
Add a function that sends a prompt to Claude with the Anthropic Python SDK and returns the text.
```

**Improved** (CONSTRAINTS, FORMAT, VERIFY)
```
Add a function ask_claude(system: str, user: str) -> str to [file].

<requirements>
- Use the official anthropic Python SDK: client = anthropic.Anthropic() (it reads ANTHROPIC_API_KEY from the environment).
- Model name comes from the constant MODEL. Set max_tokens explicitly.
- Pass the instructions in the system parameter and the data in the user message.
- Catch API errors, retry once, then raise a clear message. Do not print the key.
- Return the text only, plus the input and output token counts so I can show the cost.
</requirements>
Add one test that uses a fake client, so it needs no internet and no key.
Before you finish, check the current SDK docs for the exact call and tell me which source you used.
```

---

## 5. Extract structured data from messy text

**Minimal**
```
Extract [fields] from the text below into a table. Write NOT FOUND if missing.

[text]
```

**Improved** (ROLE, XML, EXAMPLES, CONSTRAINTS, FORMAT, VERIFY)
```
You are a careful data analyst. Extract the fields below from each document.

<fields>
invoice_number, date (YYYY-MM-DD), supplier, total_amount (number), currency
</fields>
<rules>
- Use only what is written in the document. Never guess.
- If a field is missing, write NOT FOUND.
- One row per document.
</rules>
<example>
Input: "Invoice 4711 from Acme GmbH, 3 May 2026, total 1.250,00 EUR"
Output: {"invoice_number":"4711","date":"2026-05-03","supplier":"Acme GmbH","total_amount":1250.00,"currency":"EUR"}
</example>
<documents>
[paste documents]
</documents>

Return a JSON list, then below it:
1. How many documents you found and how many rows you returned.
2. Every field that you marked NOT FOUND.
3. Any value you were unsure about.
```

---

## 6. Summarise a long document with sources

**Minimal**
```
Summarise this document for a manager in one page.
```

**Improved** (CONTEXT, XML, FORMAT, CONSTRAINTS, VERIFY)
```
<audience>A department head, 2 minutes to read, not technical.</audience>
<task>Summarise the document below.</task>
<rules>
- Maximum 200 words, 5 bullets.
- After every bullet, put the section or page it comes from in brackets.
- Include exceptions and conditions, not only the main rule.
- Do not add anything that is not in the document.
</rules>
<document>
[paste]
</document>

After the summary, list 3 statements from your bullets and quote the exact sentence from the document that supports each.
```

---

## 7. Analyse a dataset

**Minimal**
```
Analyse this CSV and tell me the 3 most interesting things.
```

**Improved** (PLAN, THINK, VERIFY, FORMAT)
```
I attached a CSV with [what it contains, one row = ...].

Step 1: Describe the columns, row count, missing values and anything odd. Do not analyse yet.
Step 2: Propose 3 questions this data can answer. Wait for my choice.
Step 3: Answer the chosen question. Show the code you ran, the result table, and 2 sentences in plain language.

Rules:
- State your assumptions (e.g. how you treated missing values).
- Pick one number from your result and show how I can check it by hand.
- Say clearly when the data cannot prove a cause, only a pattern.
```

---

## 8. Debug an error

**Minimal**
```
This error appears: [paste]. Fix it.
```

**Improved** (CONTEXT, THINK, SMALL, VERIFY)
```
<problem>[what I expected] but [what happened].</problem>
<error>
[paste full error text]
</error>
<code>
[paste the relevant function or file path]
</code>

1. Explain the most likely cause in two sentences.
2. Give the smallest change that fixes it. Do not refactor anything else.
3. Tell me how to confirm that it is fixed (a command or a test).
4. If you are not sure, name the one thing you would check first.
```

---

## 9. Write tests and a first eval

**Minimal**
```
Write tests for [function].
```

**Improved** (ROLE, EXAMPLES, CONSTRAINTS, VERIFY)
```
You are a test engineer. Write pytest tests for [function] in [file].

<cover>
- The normal case.
- Empty or missing input.
- A value of exactly zero (it is often mistaken for "missing").
- Invalid input, which must raise a clear error.
</cover>
<rules>
- Tests must run without internet or an API key. Use a fake client.
- One behaviour per test, with a descriptive name.
</rules>
Then run the tests. If one fails, tell me whether the bug is in the code or in the test. Do not change the code without asking.

Also propose a small eval for the AI part: 10 test inputs with the expected answer, and 3 automatic checks (for example: every number in the output exists in the input).
```

---

## 10. Review AI output (find the problems)

**Minimal**
```
What is wrong with this answer?

[answer]
```

**Improved** (ROLE, XML, FORMAT)
```
You are a strict reviewer at a bank's risk team.

<source>
[source data]
</source>
<ai_answer>
[the answer to check]
</ai_answer>

Check against the source only. Return a table with these columns: claim, supported (yes / no / partly), where in the source, problem.
Then give a verdict in one sentence: ready to use, ready after fixes, or not ready. Name the three most important fixes.
```

---

## 11. Design a workflow or agent

**Minimal**
```
Design an AI workflow for [process]. List the steps.
```

**Improved** (ROLE, PLAN, FORMAT, CONSTRAINTS)
```
You are an AI solutions architect at a bank. Design a workflow for [process].

<context>
Today: [how the process works, who does it, how long it takes].
Data available: [list]. Data that must not leave the bank: [list].
</context>

Return:
1. A flow in one line: trigger -> data -> AI step -> human check -> output.
2. For each step: who or what does it, which tool (e.g. Claude API, Copilot agent), and what can go wrong.
3. Where a human must decide, and why.
4. How we measure success: 3 numbers, with how to get them.
5. The thinnest prototype I can build in one hour, and what I would add in production (logging, access rights, approved tools).
Mention GDPR and the EU AI Act only where they change a decision.
```

---

## 12. Improve a prompt

**Minimal**
```
Improve this prompt: [prompt]
```

**Improved** (THINK, VERIFY, SMALL)
```
Here is a prompt and 3 outputs it produced.

<prompt>
[prompt]
</prompt>
<outputs>
1. [output 1]
2. [output 2]
3. [output 3]
</outputs>

For each output say what is wrong. Then find what the prompt has in common with those problems.
Change one thing in the prompt, not several, and explain why. Give the new prompt in full.
Tell me how I can re-test it on the same 3 inputs and what result would show that it is better.
```

---

## 13. Explain it to a non-technical person (and the README)

**Minimal**
```
Explain this project in simple words: [description]
```

**Improved** (CONTEXT, FORMAT, CONSTRAINTS)
```
Write a 2-minute explanation for a business manager who has never used AI tools.

<project>[what it does]</project>
Structure:
1. The problem, in one sentence.
2. What the tool does, with one concrete example.
3. What it cannot do or gets wrong sometimes.
4. How we know it works (the checks I run).
Rules: no jargon, no more than 150 words, one real number if I gave you one.

Then write a short README.md: what it does, how to run it, how to test it, known limits.
```

---

## 14. Say it in the interview (one-liners)

- "Let me repeat the task so we mean the same thing."
- "I'll give the model the data, the rules and the format, and let it say NOT FOUND instead of guessing."
- "This is a first draft. Now I check the numbers against the source."
- "With more time I'd build a test set of ten examples and measure it."
- "A person decides; the AI prepares."

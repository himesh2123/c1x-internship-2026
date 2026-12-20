Day 9 - Prompt Engineering

Date: 20 Dec 2026 | Time spent: ~1.5 hrs

What I did today:
Picked five basic, vague prompts, rewrote each one using clear goals, context, constraints, and formatting, and compared how much better the outputs got.

Main takeaway:
Most bad AI answers just come from leaving out context or format instructions. Giving the model a clear task, audience, word limit, and output format makes a huge difference on the first try.

Questions / stuck on:
- How do you know when a prompt has too many constraints and starts hurting the output quality?
- When comparing prompt results, what is the best way to keep tests fair if the AI gives slightly different answers each time you run the same prompt?

Sources:
- https://cloud.google.com/discover/what-is-prompt-engineering
- https://www.aibuilderclub.com/blog/prompt-engineering-guide-2026

---

Five Prompts: Before vs After

Prompt 1: Explaining a technical topic
- Weak prompt: Explain overfitting.
- Improved prompt: Explain overfitting in machine learning in under 100 words for a computer science student who knows basic Python. Use one simple real-world example and finish with one way to fix it.
- Comparison: The weak prompt gives a long textbook definition with extra jargon. The improved prompt gives a short, easy-to-remember explanation with a concrete example and fix right away.

Prompt 2: Summarizing study notes
- Weak prompt: Summarize these notes. (with pasted text)
- Improved prompt: Summarize the notes below into 5 bullet points. Highlight key definitions first, keep each bullet under 20 words, and skip any intro or outro text.
- Comparison: The weak prompt writes a dense paragraph that is harder to revise from. The improved prompt gives clean, scannable bullets formatted for quick exam review.

Prompt 3: Writing a professional email
- Weak prompt: Write an email to my mentor asking for a quick call.
- Improved prompt: Write a polite, direct email to my internship mentor Prasad asking for a 15-minute call this week to clarify my Day 10 coding task. Keep it under 90 words, use a clear subject line, and avoid overly formal filler phrases.
- Comparison: The weak prompt sounds generic and padded with fluff. The improved prompt is ready to send immediately and sounds like a normal message from an intern.

Prompt 4: Debugging Python code
- Weak prompt: Fix my Python code. (with pasted code)
- Improved prompt: Review the Python code below for bugs or edge cases. First explain what is causing the issue in 2-3 lines, then give the fixed code with short comments on only the lines you changed.
- Comparison: The weak prompt sometimes rewrites the whole script without explaining what went wrong. The improved prompt explains the actual bug clearly and keeps the changes minimal.

Prompt 5: Comparing two options
- Weak prompt: Compare supervised and unsupervised learning.
- Improved prompt: Compare supervised and unsupervised learning in a simple 4-row table covering: data type, main goal, common algorithm, and one AdTech example. Add one sentence below the table stating when to pick which.
- Comparison: The weak prompt gives a wall of text that makes side-by-side comparison slow. The improved prompt lays everything out neatly so it is easy to scan and reuse in a report.

---

Key Prompting Rules I Learned Today
- Be specific with the task and use clear action verbs (explain, summarize, compare, fix).
- Give context and audience so the tone and depth match who is reading it.
- Set constraints like word limits and output format (bullets, table, short code block).
- Tell the model to skip unnecessary intros/outros when you just want the answer.

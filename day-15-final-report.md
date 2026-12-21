Day 15 - Final Report and Wrapping Up

Date: 21 Dec 2026 | Time spent: ~2 hrs

What I did today:
Answered the 5 machine learning questions I wrote down back on Day 6, reviewed the whole 15-day repo from Day 1 to Day 14, and put together a final summary of what I learned and built during this C1X technical internship onboarding.

Main takeaway:
Consistency matters more than trying to memorize everything in one day. Breaking down Git, AI fundamentals, ML, prompt engineering, Python scripting, and AdTech applications into small daily notes—and actually committing them to GitHub—made everything stick way better.

Questions / stuck on:
- Looking back across all 15 days, which area should I go deepest into next—backend/API engineering with Python, or applied ML/data engineering?
- What is the best way to turn rtb_log_analyzer.py into a small web API (for example with Flask or FastAPI) as a next project?

Sources:
- My own notes from Days 1-14 in c1x-internship-2026
- https://developers.google.com/machine-learning/crash-course

---

Answers to My 5 ML Questions from Day 6

1. How do you tell when a model is overfitting vs underfitting, and how do you fix it?
- Overfitting happens when the model does great on training data but badly on new test data—basically memorizing instead of learning. You fix it with more data, simpler models, regularization, or cross-validation.
- Underfitting happens when it does badly on both training and test data because it is too simple to catch the pattern. You fix it by adding better features or using a more capable model.

2. Why do people say "garbage in, garbage out" for ML? What makes a real-world dataset bad?
Because a model can only learn from what you feed it. Missing values, duplicate rows, wrong labels, outdated records, or heavily skewed/biased samples will all make the model's predictions unreliable no matter how good the algorithm is.

3. Why can accuracy be misleading, and when would you use precision or recall instead?
If 99% of ad requests are normal and only 1% are fraud, a dumb model that always guesses "normal" gets 99% accuracy while catching zero fraud.
- Precision matters when false alarms are expensive (you want to be sure when you flag something).
- Recall matters when missing a real case is expensive (like catching as much ad fraud or spam as possible).

4. If a company has very little labeled data, how do they decide between supervised and unsupervised learning?
If they have zero labels, they usually start with unsupervised learning (like clustering) to explore patterns and group similar users or items first. If they can afford to label a small set, they can combine manual labeling with simpler supervised models or use pre-trained models before collecting more data.

5. Why does a model's accuracy drop over time after it goes live (model drift), and how do teams keep it updated?
Real-world behavior changes—users pick up new habits, seasons shift, competitors change bids, and new bot patterns appear. Teams catch drift by monitoring live metrics and error rates, then retrain the model regularly on fresh data.

---

15-Day Internship Summary

Week 1: Foundations (Days 1-7)
- Day 1: Set up GitHub and created the c1x-internship-2026 repository.
- Day 2: Practiced core Git commands (init, add, commit, push, pull, status, log, branch, clone).
- Day 3: Built my GitHub profile README (himesh2123) and pinned key repositories.
- Day 4: Documented my Python project (autalksic) and TOC notes in Markdown.
- Day 5: Learned the basics of AI, ML, deep learning, generative AI, and key LLM terms.
- Day 6: Covered supervised, unsupervised, and reinforcement learning, and wrote 5 follow-up questions.
- Day 7: Reviewed Week 1 and put together a 10-question self-quiz.

Week 2: Practical AI, Coding, and Industry Context (Days 8-15)
- Day 8: Compared ChatGPT and Gemini side by side and verified their answers against official sources.
- Day 9: Practiced prompt engineering by rewriting 5 weak prompts and comparing the outputs.
- Day 10: Practiced AI-assisted coding with a Python CLI script and explained it step by step.
- Day 11: Wrote a one-page case study on AI in programmatic advertising and real-time bidding (RTB).
- Day 12: Covered Responsible AI (bias, privacy, ethics) and wrote 5 practical rules.
- Day 13: Compared 4 tech career paths (Backend, Data, ML/AI, and SRE/DevOps) and mapped next skills.
- Day 14: Built and tested the RTB Bid and Log Analyzer (rtb_log_analyzer.py) with JSON storage (rtb_logs.json).
- Day 15: Answered the 5 ML questions from Day 6 and wrapped up the final report.

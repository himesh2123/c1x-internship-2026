Day 12 - Responsible AI

Date: 20 Dec 2026 | Time spent: ~1.5 hrs

What I did today:
Looked into the main risks around Responsible AI—bias, privacy, and ethics—especially how they show up in real-world tech and AdTech. Wrote down five practical rules I think any team should follow when building or using AI.

Main takeaway:
An AI model isn't automatically fair just because it's math. It learns from human data, so if the data is biased or pulls in private info it shouldn't have, the model will repeat those mistakes at scale.

Questions / stuck on:
- When a dataset already reflects historical bias, how do teams decide what counts as a "fair" adjustment without just introducing a different kind of bias?
- With privacy laws getting stricter, how much user data can AdTech models actually use to target ads without crossing the line?

Sources:
- https://ai.google/responsibility/principles/
- https://www.ibm.com/topics/ai-ethics



Key Issues in Responsible AI

1. Bias
AI learns patterns from past data. If that training data favors one group or leaves another group out, the model copies those same unfair patterns. For example, a hiring tool trained on old resumes might downgrade qualified candidates from underrepresented backgrounds, or an ad model might only show high-paying job ads to certain demographics.

2. Privacy
AI systems often need huge amounts of data to work well, which creates real privacy risks. People's personal info can be collected without clear permission, kept longer than needed, or even leaked through model outputs. In AdTech, this is a big reason tracking is shifting away from third-party cookies toward anonymized or contextual data.

3. Ethics and Accountability
Because AI models often act like black boxes, it can be hard to explain why a system made a specific choice (like rejecting a loan, flagging an account, or blocking an ad). Ethics is about making sure humans stay responsible for those decisions instead of just blaming "the algorithm."



My 5 Rules for Responsible AI

1. Don't feed private or sensitive data into AI tools
Never paste passwords, API keys, customer details, or confidential company files into public AI chats or unapproved models. Only use data you actually have permission to process.

2. Always verify outputs before using them
AI can sound confident while being flat-out wrong or biased. Any fact, number, code snippet, or recommendation from an AI should be double-checked by a human before it goes into production or a report.

3. Test for bias across different groups
Before trusting a model, check if its accuracy or recommendations are noticeably worse for certain ages, locations, genders, or languages. Fixing bad training data early is way easier than cleaning up unfair decisions later.

4. Be transparent when AI is involved
Users should know when they are talking to an AI or when an automated system made a decision that affects them. Hiding it breaks trust and usually backfires.

5. Keep a human in the loop for important calls
AI is great for sorting data, flagging patterns, and giving a first draft, but high-stakes decisions (hiring, finance, medical, or major business changes) should always have a real person making the final call and taking responsibility.

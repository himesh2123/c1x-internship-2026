Day 6 - Machine Learning

Date: 19 Dec 2026 | Time spent: ~1.5 hrs

What I did today:
Read up on the 3 main types of machine learning with some basic examples, and wrote down 5 questions to come back and answer on Day 15.

Main takeaway:
The main difference between the three types just comes down to whether the data you give the model has answers attached to it or not (or if it learns by trial and error).

Questions / stuck on:
Listed 5 questions at the bottom that I want to look into properly before the final report.

Sources:
- https://developers.google.com/machine-learning/crash-course
- https://scikit-learn.org/stable/user_guide.html

---

The 3 Types of Machine Learning

1. Supervised Learning
You feed the model data that already has the right answers ("labels") included, so it learns how to map inputs to outputs. After training, you can give it new data and it predicts the answer.
- Classification = predicting a category (like spam vs not spam)
- Regression = predicting a number (like house prices or ad revenue)
- Example: predicting whether someone will click an ad based on past clicks.

2. Unsupervised Learning
Here the data has no labels at all. The model just looks through the data and tries to find patterns or group similar things together on its own (clustering).
- Example: grouping website visitors with similar browsing habits into different audience segments.

3. Reinforcement Learning
Basically trial and error. An agent interacts with an environment, gets rewarded when it does something right, and penalized when it messes up. Over time it figures out the best strategy to get the highest reward.
- Example: adjusting ad bids in real time based on whether the ads actually convert.

---

5 Questions to Answer on Day 15
1. How do you actually tell when a model is overfitting (just memorizing the training data) vs underfitting, and what are the easiest ways to fix it?
2. Why do people always say "garbage in, garbage out" for ML? What usually makes a real-world dataset bad?
3. Why can accuracy be misleading (for example, with fraud detection or ad clicks), and when would you use precision or recall instead?
4. If a company has very little labeled data, how do they decide whether to go with supervised or unsupervised learning?
5. Why does a model's accuracy drop over time after it's live (model drift), and how do teams keep it updated?

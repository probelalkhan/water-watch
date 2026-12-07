# Phase 2: Rival and Forecaster

Two parts. Check part A before you build part B.

**The idea:** A forecast only counts if it beats a guess that costs nothing. A tiny neural network is a stack of small calculators, nudged again and again to shrink the miss. It earns its place on days it never saw.

## Predict

First, say out loud what phase 1 hands to this phase. Then answer on paper:

1. The free guess says: next week's oxygen will be the same as today's. Across 2026, how far off is it on average, in mg/L?
2. Will the neural network beat that guess? What average miss do you expect from it?

## Plan

Give the agent the prompt from the README. Read its plan. Approve it when it matches the two parts below.

## Part A: Rival

### It must

- Set the exam apart. The exam is every day from 2026-01-01 on. Everything before is for learning. Keep these two dates in one place, because part B uses them too.
- Score the free guess on the exam days: its guess for a day is the oxygen on that day, and the truth is the `answer` seven days later.
- The score is the average miss, ignoring direction. A guess of 12 for a truth of 11 is a miss of 1, and so is a guess of 10.
- Skip exam days that have no answer yet.
- Give later parts the score and the number of exam days.

### It must not

- Pick the exam days at random. The exam is the most recent stretch of days.

### Done when

- 333 exam days.
- The free guess misses by 0.84 mg/L on average. How close was your guess?

## Part B: Forecaster

### It must

- Learn from the clue table rows dated up to 2025-12-31. Test on the rows dated from 2026-01-01. Use the same two dates as part A.
- Use a neural network from scikit-learn: `MLPRegressor` with two hidden layers of 16 and 8 units, learning rate 0.003, at most 150 rounds, random state 42.
- Scale the clues before they reach the network. Scale the answer too, and turn the prediction back into mg/L.
- Score it on the test rows with the same average miss as part A.
- Learn once and reuse the result. Learning takes under a second.
- Give later parts three things: the forecast for the latest day, the date that forecast is for (seven days after the last reading), and the network's average miss. Also the number of learning rows and test rows.

### It must not

- Learn from any row dated 2026-01-01 or later. That is the exam.

### Done when

- 1,825 learning rows and 333 test rows.
- The network misses by about 0.61 mg/L. Anything from 0.55 to 0.70 is fine. It must be lower than the free guess's 0.84. If it is not, find out why before you move on.
- The forecast is for 13 December 2026 and is about 12.6 mg/L.
- Print the free guess and the network side by side: 0.84 and 0.61.

## Explain

Say each answer out loud first. Then check it with the agent.

1. Why is the exam the latest year and not random days from all five years? Hint: a random day sits between two days the model already saw.
2. Why do we score the network on 2026 and not on 2021 to 2025? Which score would look better, and why would it fool us?
3. Try one change in part A. Make the free guess smarter: the average of today and the 6 days before. Predict first: better or worse than 0.84? Run it. It misses by 0.78. A small win, and the network still beats it. Put the simple guess back.
4. Try one change in part B. Cut the 150 rounds to 5. Predict first: what happens to the miss? Run it. Put it back.

## Stretch

Add your extra clue from phase 1. Does the miss go down? If not, was the clue useless, or is the network too small to use it?

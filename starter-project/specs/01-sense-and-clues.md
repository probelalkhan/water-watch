# Phase 1: Sense and Clues

Two parts. Check part A before you build part B.

**The idea:** Real data has holes, and a model never sees the future. Start with one honest row for every day. Then turn the past into clues.

## Predict

Answer both on paper before you touch Antigravity.

1. The river file has a line for every day from 1 January 2021 to 6 December 2026. That is 2,166 days. On how many days do you think the oxygen sensor reported no number?
2. You want to forecast the oxygen seven days from today. Which of these can you use as a clue? (a) Today's oxygen. (b) Yesterday's oxygen. (c) Today's water temperature. (d) The oxygen three days from now. (e) The time of year.

## Plan

Give the agent the prompt from the README. Read its plan. Approve it when it matches the two parts below.

## Part A: Sense

### It must

- Read `data/potomac_daily.rdb`, which is already in this folder. Do not download anything. It is tab separated. Lines that start with `#` are comments. The first remaining line is the header. The line after it only describes formats and is not data.
- Keep four measurements. Find them by the code in the column name, and skip the columns that end in `_cd`, which are quality flags:

| Code | Name to use | Meaning |
| --- | --- | --- |
| 00010 | temp | water temperature, degrees C |
| 00060 | flow | river flow |
| 00095 | cond | conductivity |
| 00300 | oxygen | dissolved oxygen, mg/L |

- Turn every value into a number. When a value is empty or is not a number, treat it as missing. The file marks sensor failures with the code `Eqp`, which means equipment malfunction.
- Make exactly one row for every calendar day, with the date as the row label.
- Fill a gap of up to 5 days in a row by drawing a straight line between the days on each side. Leave longer gaps empty.
- Give later parts one way to get this table.

### It must not

- Fill gaps with zero.

### Done when

Ask the agent to print these. Do not take its word for them.

- 2,166 rows. First date 2021-01-01. Last date 2026-12-06.
- Before filling, the oxygen column has 38 empty days. After filling, 0. Was your guess close?
- The last row, 6 December 2026: oxygen 11.3, temp 9.6, flow 6640, cond 260.

## Part B: Clues

### It must

- Build a table with one row for every day and these five clues:
  - `oxygen_today`
  - `oxygen_yesterday`
  - `water_temp`
  - `season_sin` and `season_cos`: the time of year as a position on a clock. Take the day of the year, turn it into an angle with `2 * pi * day_of_year / 365.25`, and use the sine and the cosine of that angle.
- Add the answer column, `answer`: the oxygen seven days after that row's date.
- Keep only rows where every clue and the answer exist.
- Give one more way to get the clues for the latest day alone. That day has no answer yet, because its answer is in the future. Phase 2 uses it for the real forecast.

### It must not

- Use any value from after the row's own date as a clue.

### Done when

- The table has 2,158 rows. It starts on 2021-01-02 and ends on 2026-11-29.
- The first row: `oxygen_today` 13.9, `oxygen_yesterday` 14.0, `answer` 13.8.
- Today's clues, for 2026-12-06: `oxygen_today` 11.3, `oxygen_yesterday` 11.6, `water_temp` 9.6, `season_sin` -0.42, `season_cos` 0.91.
- Look back at your clue guesses. Which one was the trap?

## Explain

Say each answer out loud first. Then check it with the agent.

1. Why fill short gaps but leave long gaps empty?
2. The data runs to 6 December. Why does the clue table stop on 29 November?
3. Why does the season use a sine and a cosine, and not the month number? Think about 31 December and 1 January.
4. Try one change. Set the gap limit from 5 days to 1. Predict first: more days stay empty, or fewer? Run it. With a limit of 1, 7 oxygen days stay empty. Put it back to 5.

## Stretch

Add one clue you think helps, for example yesterday's river flow. Keep it out of phase 2 until you have the first score. Then see if your clue lowers the miss.

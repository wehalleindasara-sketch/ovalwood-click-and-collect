# Working rules

| Rule | What it protects us from (case evidence) | What it costs |
|---|---|---|
| Nobody pushes directly to `main`; use a branch and pull request | Prevents unreviewed changes reaching production. The 25 November AI change affected 60 files in one commit with no review. | Small fixes take longer because a branch and pull request are required. |
| At least one other person approves functional or security changes | Gives another person a chance to spot a mistake. The AI change removed the ready-route access check. | Reviewer time and waiting if the partner is unavailable. |
| Required tests must pass before merge; tests cannot be deleted or weakened without an explanation and replacement coverage | Prevents regressions in capacity, shop closing, vouchers and access control. The AI change deleted `tests/test_limits.py`. | Tests take time to write and maintain; flaky tests can delay a merge. |
| Keep pull requests small, aiming for no more than 200 changed lines where practical | Makes changes easier to understand. The AI change added 2,914 and removed 2,377 lines across 60 files. | Large features may need to be split and coordinated across multiple pull requests. |
| Keep secrets out of source code and logs | Prevents message keys and customer information being exposed. The AI settings diff added a fallback message key in code. | Secret-store setup and rotation require time. |

## Evidence to add from the shared repository

The assessment requires at least two of your partner's changes to be reviewed and at least two of your own changes to be reviewed. If there is no partner, ask the tutor to act as reviewer.

| Evidence | Add the real link and details |
|---|---|
| Review I received 1 | Reviewer: `kavimadushan586-cyber`, 31 December 2026. Question: how does the system stop two users booking the same collection slot at the same time? Risk: a manual release can bring human error or a missed failed check. Good point: the failed test, the repair and the live address are documented. [Pull request 8](https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/pull/8). My answer: the question was right, and the manual release is a known weakness. Screenshots: `review_1_received`, `review_3_my_answers`. Repair: [pull request 9](https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/pull/9), commit `df008c0`. The app now locks the database before it counts, and a test with 20 customers at once checks it. Screenshot: `review_5_repair_pull_request_9`. |
| Review I received 2 | Reviewer: `sumenathero907-ship-it`, 31 December 2026. Question: which steps restore the previous working version? Risk: recovery takes longer if the previous version is not kept. Good point: the protection of secrets and the use of one tested image are explained. [Pull request 8](https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/pull/8). My answer: the steps are in the README, and going back took 16 seconds in my practice. Screenshots: `review_2_received`, `review_3_my_answers`. |
| Review I wrote for partner change 1 | **To complete:** add URL and one question, one risk and one positive point from the actual review. |
| Review I wrote for partner change 2 | **To complete:** add URL and one question, one risk and one positive point from the actual review. |

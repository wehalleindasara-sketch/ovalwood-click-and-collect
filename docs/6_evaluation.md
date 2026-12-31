# Evaluation

## 1. The way of working (about 150 words)

Ovalwood's current release process is manual: Kofi copies files to the server on Sunday night, enters database SQL by hand, restarts the application and checks the home page on his phone. There is no saved previous version and no reliable confirmation that tests still pass. The release on Sunday 11 October was followed by an outage on Monday 12 October from 07:50 to 10:20 after a database column was missing. The AI clean-up released on 29 November was followed by another outage on 30 November.

I recommend protected branches, small pull requests, independent automated tests and a second-person review for high-risk changes. Tests must not be deleted or weakened without explanation and replacement coverage. Secrets must stay outside source code. These controls directly address the unreviewed AI change, which affected 60 files and removed important tests. The team should also retain a known-good release and practise rollback. This creates extra review and maintenance work, but is safer than relying on one manual Sunday release.

## 2. Performance (about 350 words)

The case-pack request log contains 6,233 requests from 30 November to 6 December 2026. The `/order` page received 1,475 requests, with an average response time of about 534 ms and a p95 of about 3,041 ms. The p95 matters because it shows that the slowest five per cent of requests take much longer than the average. The home page had a p95 of 676 ms; `/ready` 155 ms; and `/pack` 375 ms.

The `/stock-export` endpoint was much slower, taking about 42–53 seconds, but it ran at 03:12 each day and had only seven requests. No customer-facing request is recorded for that endpoint, so the log does not show customers directly noticing the delay. It may still consume server or database resources.

For `/order`, the peak-period comparison is stark. Between 16:00 and 18:00 there were 472 requests, average response time was about 1,164 ms and p95 was 3,415 ms. During the rest of the day there were 1,003 requests, average was about 238 ms and p95 was 308 ms. The peak-period p95 is about eleven times higher. This is the clearest measured customer performance problem and should be a priority for profiling and load testing.

There were 62 HTTP errors across Monday 30 November. Between 08:05 and 09:40, 60 requests were recorded and all 60 returned HTTP 500 errors: 31 home-page, 16 `/order`, three `/pack` and 10 `/ready` requests. The AI clean-up was released on Sunday 29 November at 21:20. This matches the outage window closely, although the log alone cannot prove the exact code-level cause.

Response time indicates how long a customer waits; p95 exposes slow experiences hidden by averages; errors can prevent ordering or status checks. These records do not prove root cause or represent every customer's network conditions. I must add measurements from my own live application before submission, because the brief requires both case-pack and live-system evidence.

## 3. Cost or energy (about 250 words)

The cloud bill rose from £96 in June to £203 in November, an increase of £107 or about 111.5%. Orders rose from 5,900 to 6,150, only about 4.2%. Cost per order therefore increased from £96 / 5,900 = about £0.0163 (1.63p) to £203 / 6,150 = about £0.0330 (3.30p). The cost per order more than doubled, so the bill increase cannot be explained by order growth alone.

The `test-old` machine is a likely waste: it was started for a test on 3 July, last signed in on 9 July, and still cost £19 each month from August to November. Its owner and dependencies should be checked before shutting it down. Web-server costs doubled from £38 to £76 in August. November usage shows two machines with eight processors in total, average load of 6% and a peak of 31%. This suggests possible over-provisioning, but capacity should only be reduced after load and resilience testing.

Log storage rose from £4 to £23. All request details have been retained since the beginning, reaching 1,150 GB with another 210 GB added monthly. This is expensive and may retain personal information longer than necessary. Retention, log rotation and aggregation should be introduced. The log-search service added £24 monthly from October and should be reviewed. Internet traffic increased from £11 to £17; the home page's 12 pictures total 18 MB, so compression and caching are practical improvements. Database cost remained almost unchanged at £41–£42.

## 4. The AI change (about 350 words)

The AI tool claimed that all tests passed and behaviour had not changed. I would not accept that claim without review. The change covered 60 files, added 2,914 lines and removed 2,377 lines in one commit, with no review. Only four diffs remain for inspection, so the other 56 files cannot be judged from the available evidence.

The money change moves rounding into the per-item calculation. Previously, the total for three breads after a 10% voucher was calculated by discounting the total: £9.30 × 0.9 = £8.37. The new code rounds the discounted unit price first: £3.10 × 0.9 = £2.79, then Python's `round(2.79)` gives 3, and three items total £9. The changed test expects £9, so it has been changed to match the new behaviour rather than independently checking the intended business rule. I would refuse this change until the rounding rule is agreed and tested. Use integer pence or decimal-safe arithmetic and test quantities and discount boundaries.

The test diff deletes `tests/test_limits.py`, removing tests for the six-order limit and closed-shop rejection. It also changes the voucher expected value. I would refuse deletion of these tests without replacement coverage. Branch protection and required tests would catch this.

The package diff removes the pinned Gunicorn version and adds unpinned `gunicorn`, `flask-easy-money-utils` and `grocerlib==0.0.3`. I would ask why each dependency is needed and check its source, version and security before accepting it. Dependency pinning and automated vulnerability checks reduce supply-chain risk.

The settings diff adds a fallback message key in source code and sets `DEBUG = True`. I would refuse both in production. Secrets belong in an encrypted secret store, and debug mode must be disabled. The ready-route diff removes the comparison between the supplied code and the stored code, then returns email and status. It also no longer safely handles a missing order before accessing its fields. This creates an access-control and error-handling problem. An authorisation test with missing, wrong and correct credentials should catch it.

## 5. Recommendations (about 300 words)

The first improvement is to prevent unsafe substitutions. A packer must see allergy requirements, and a replacement must not be confirmed until the customer agrees. This is first because an incorrect product could cause serious allergy harm. It needs a visible allergy field and tests for pending, declined and approved responses.

Second, make ready notifications accurate. A message must only be sent after the shop marks the order ready. This addresses the false-ready complaint. Add notification-state tests, message logs and a retry procedure.

Third, introduce a reviewed pipeline and safe rollback. The case records two Monday outages: 12 October, 07:50–10:20, and 30 November, 08:05–09:40. Automated tests, a container build, staging smoke tests and a reviewed production release reduce the chance of another failed manual deployment. A rollback must be rehearsed and recorded with actual times.

Fourth, improve peak-period ordering performance. The `/order` p95 between 16:00 and 18:00 was 3,415 ms compared with 308 ms outside that period. Profile the order route and database queries, check resource contention and run a load test using the observed peak traffic. This should reduce peak waiting, but scaling may increase cost; compare p95 and cost per order before and after.

Fifth, control cloud waste. The bill rose £107, while orders increased only 250. Confirm whether `test-old` is unused, review the log-search service, set log retention and optimise the 18 MB home-page images. Reduce web-server capacity only after load testing because excessive cost reduction could affect reliability.

Sixth, confirm each shop's capacity and enforce the station's 18:00 last collection time. Ben's six bags per half hour must not be assumed to mean six orders without checking order sizes. Rosa should confirm the capacity unit and each shop's setting. These changes reduce overbooking and customers arriving after closing.


### Practical AI-use rules

| The AI tool may… | It protects us from… | It costs us… |
|---|---|---|
| Explain unfamiliar code and suggest tests, but not decide whether a change is safe. | Accepting confident but incorrect explanations or test ideas without checking. | Time for the developer to verify suggestions against the code and requirements. |
| Draft small changes on a separate branch, but not push or merge to `main`. | Unreviewed generated code reaching the live application. | Extra branch, pull-request and review steps. |
| Help with code and tests, while a person reviews every change and a second person checks security, money and personal-data changes. | Access-control, pricing and privacy defects being missed. | Reviewer time and possible delays when the partner is unavailable. |
| Use only anonymised examples; never receive customer records, passwords or keys, and never deploy by itself. | Leaks of personal data or credentials and uncontrolled production changes. | Time to anonymise examples, manage secrets and keep deployment under human control. |

## References

- London Management Qualifications (2026) *Unit 5: Software Engineering and Cloud Deployment – Assignment brief*. Issue 1, December 2026.
- Ovalwood Grocers (2026) *Interviews, 1 and 2 December 2026*. Case pack.
- Ovalwood Grocers (2026) *How We Release*. 2 December 2026. Case pack.
- Ovalwood Grocers (2026) `data/requests.csv`, `data/releases.txt`, `data/cloud_bill.csv` and `data/usage.txt`. Case pack.
- Ovalwood Grocers (2026) `ai_change/1_money.diff`, `2_tests.diff`, `3_packages.diff`, `4_settings.diff` and `summary.csv`. Case pack.

# Monitoring and cost

## Speed and errors

Source: `data/requests.csv`, 30 November–6 December 2026 (6,233 request records). Average and p95 are milliseconds. p95 means 95% of recorded requests completed at or below that time. Errors below are HTTP status codes 400 or higher.

| Page | Requests | Average (ms) | p95 (ms) | Errors |
|---|---:|---:|---:|---:|
| `/` | 2,950 | 604 | 676 | 31 |
| `/order` | 1,475 | 534 | 3041 | 30 |
| `/pack` | 326 | 306 | 374 | 3 |
| `/ready` | 1,475 | 91 | 155 | 10 |
| `/stock-export` | 7 | 47545 | 52023 | 0 |

The customer-facing `/order` page has a p95 of about 3,041 ms (3.04 seconds), even though its overall average is about 534 ms. The time-of-day comparison is more revealing: for `/order` requests from 16:00 up to (but not including) 18:00, there were **472 requests**, the average was about **1,164 ms**, and p95 was **3,415 ms**. For the rest of the day, there were **1,003 requests**, the average was about **238 ms**, and p95 was only **308 ms**. The busy-period p95 is therefore about eleven times the p95 outside that period. This strongly suggests a peak-period performance problem affecting customers when orders are being placed before collection.

The `/stock-export` endpoint ran at **03:12 every day** in the sample, once per day. It took approximately 42–53 seconds per run. No customer-facing request is recorded at that endpoint; it appears to be a scheduled back-office export, so the request data gives no evidence that customers directly notice its slow response. It may still consume server or database resources, so it should be scheduled and monitored without assuming it is a customer-page delay. The home page has a p95 of about 676 ms, `/ready` about 155 ms, and `/pack` about 375 ms.

The 16:00 and 17:00 hours are the busiest, with 1,003 requests each. Their `/order` response times are particularly slow, with p95 values around 3 seconds. This matches Ben's interview evidence that orders arrive together before 17:00 collection. It is a likely period of customer impact, although the request log does not prove the reason for the slow responses.

On Monday 30 November, between **08:05 and 09:40 inclusive**, the request log records **60 requests and all 60 returned HTTP 500 errors**. These failures affected `/`, `/order`, `/pack` and `/ready`: 31, 16, 3 and 10 requests respectively. This is not merely suspicious: during the recorded outage window every logged request failed. The AI clean-up was deployed on Sunday 29 November at 21:20, so the timing is a strong association, although the logs alone do not prove the precise code-level cause of every failure. The earlier 11 October release also caused a Monday outage from 07:50 to 10:20 because a database column was missing.

For customers, response time is how long they wait for a page. p95 shows slower experiences that an average can hide. Errors can stop customers ordering or checking a collection status. These figures do not identify every customer's experience, prove the root cause, or tell us whether every failed request resulted in a lost order.

### Daily summary

| Date | Requests | Average (ms) | p95 (ms) | Errors |
|---|---:|---:|---:|---:|
| 2026-11-30 | 953 | 495 | 677 | 62 |
| 2026-12-01 | 953 | 505 | 677 | 1 |
| 2026-12-02 | 953 | 504 | 683 | 1 |
| 2026-12-03 | 953 | 488 | 668 | 2 |
| 2026-12-04 | 953 | 516 | 677 | 4 |
| 2026-12-05 | 734 | 511 | 673 | 2 |
| 2026-12-06 | 734 | 507 | 666 | 2 |

### My own live application

The assignment also requires measurements from my own live application. These must be measured after deployment and must not be replaced with case-pack figures.

- Date and time measured: **[add actual date/time]**
- Test method, location and device: **[add actual method]**
- Requests, average, p95 and errors: **[add actual results]**
- Difference from case-pack figures and possible explanation: **[add analysis]**

## Cost

Source: `data/cloud_bill.csv` and `data/usage.txt`.

| Month | Bill (£) | Orders | Cost per order (£) |
|---|---:|---:|---:|
| June | 96 | 5,900 | 0.0163 |
| November | 203 | 6,150 | 0.0330 |

The bill increased by £107, approximately 111.5%, while orders increased by only 250, approximately 4.2%. Cost per order increased from about 1.63p to 3.30p, an increase of about 102.8%. The increase is therefore not explained by order growth alone.

The web-server cost increased from £38 in June to £76 in August and stayed at £76 through November. November usage shows two machines with eight processors in total, average load 6% and peak load 31%. This suggests spare capacity, but the machines should not be reduced until load testing and resilience requirements are checked.

The `test-old` machine cost £19 per month from August to November. It was started for a test on 3 July and last signed in on 9 July. This is a strong candidate for avoidable idle spending. Confirm ownership and dependencies, then shut it down if unused.

Log storage increased from £4 to £23. The usage note says all requests with all details have been kept since the beginning: 1,150 GB stored and another 210 GB each month. This is both a cost and privacy risk. Introduce a justified retention period, rotate logs, aggregate operational metrics and avoid recording personal data.

The log search service added £24 per month from October. Confirm whether it is used and whether a cheaper tier meets the support need. Internet traffic rose from £11 to £17. The home page loads 12 pictures totalling 18 MB; resizing, compression and caching could reduce traffic. Database cost stayed almost level (£41 to £42), as did domain and messages (£2).

## Energy (optional)

The provider estimates 118 kWh for all machines in November. CO2e would be calculated as 118 kWh multiplied by the carbon intensity for the data-centre location. The case pack instructs the learner to look up and date that carbon-intensity figure. **Add the authoritative source, location and access date before using a CO2e result; no unsupported estimate is included here.**

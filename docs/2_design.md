# Design pack

## Architecture

```mermaid
flowchart LR
  customer[Customer phone / browser] -->|HTTPS: order, collection slot, contact and replacement choice| app[Flask application]
  packer[Packer shop tablet] -->|HTTPS: view shop orders and update status| app
  app -->|SQL queries| db[(Database)]
  app -->|API request: confirmation and ready notification| msg[Message service]
  app -->|Logs, errors, latency and health metrics| mon[Monitoring]
  mon -->|Alert| kofi[Part-time developer / support]
```

Customers and packers initiate requests to the Flask application. The application reads and writes the database. The database does not contact customers directly: the application requests messages from the message service after validating the order state. Monitoring receives operational information and alerts the developer.

## Data model

The first eight rows describe the starter code as it exists. The later rows are proposed additions.

| Table | Field | Type | Why do we need it? Is it personal data? |
|---|---|---|---|
| orders | number | INTEGER | Identifies an order; not personal data by itself |
| orders | shop | TEXT | Identifies the shop handling the order |
| orders | email | TEXT | Sends order messages; personal data |
| orders | time | TEXT | Existing collection time field |
| orders | status | TEXT | Records the order lifecycle: open, ready and collected |
| items | number | INTEGER | Links an item to its order |
| items | name | TEXT | Identifies the product |
| items | quantity | INTEGER | Records the quantity ordered |
| orders | collection_date | TEXT (ISO date) | Distinguishes the same collection time on different days |
| orders | collected_at | TEXT (ISO date-time, nullable) | Records actual collection and starts the proposed retention period |
| orders | pin_hash | TEXT | Stores a salted hash of the PIN, not the plain PIN |
| orders | wrong_tries | INTEGER | Counts consecutive incorrect PIN attempts |
| orders | locked_until | TEXT (ISO date-time, nullable) | Records when status checks can resume after a lock |
| items | replacement_response | TEXT (nullable) | Records the customer's decision for this specific missing item: pending, approved or declined |
| shops | shop | TEXT | Identifies each shop |
| shops | capacity | INTEGER | Stores the confirmed capacity for a shop and collection period |
| shops | last_collection_time | TEXT | Stores the latest permitted collection time for that shop |
| items | unit_price_pence | INTEGER | Saves the price on the order date; 310 represents £3.10 |
| items | allergy_notes | TEXT (nullable) | Records relevant allergy information and displays it to the packer; sensitive personal data requiring restricted access |
| items | replacement_suggested | TEXT (nullable) | Records the product suggested by the packer for this specific missing item |

**Capacity:** Ben says he can pack six bags in half an hour, not necessarily six orders. Six orders is therefore only a provisional proxy. Rosa must confirm whether capacity is measured in orders or bags and confirm each shop's limit. The number booked for a slot can be calculated by counting orders for the same shop, collection date and collection time; it need not be stored as a separate counter.

**Email retention:** A proposed policy is to delete or anonymise the email 30 days after `collected_at`, unless a documented legal or support reason requires longer. Uncollected orders need a separate review rule because `collected_at` is null. The 30-day period is a proposal for business/legal review, not a confirmed legal requirement.

**Price:** If bread cost £3.10 when the order was placed, yesterday's order should still show £3.10 when today's price is £3.40. Store 310 pence as an integer to avoid binary floating-point money errors.

## Decision records

### Decision 1: Order reference and PIN rather than mandatory customer accounts

- **Situation:** Jonah has five minutes and wants to check whether his order is ready without typing his address again.
- **Choices:** A. Require a customer account and sign-in. B. Give each order a reference and private PIN.
- **Decision and reason:** Choose B for the first release. It is quicker for occasional customers and avoids collecting account details that are not needed for a simple status check.
- **What it costs us:** The application must generate and protect PINs, rate-limit attempts, handle lockouts and provide a safe recovery route. A four-digit PIN has a limited number of combinations. Someone with an order reference could deliberately cause a lockout, inconveniencing the customer. The PIN is not as strong as a full account with multi-factor authentication.
- **When to review:** Review after customer feedback, repeated lockouts or any unauthorised status disclosure. Consider a longer PIN or account-based access if evidence shows the risk is too high.

### Decision 2: Store capacity in the database rather than hard-coding it

- **Situation:** Mill Street has a stated packing limit, while the other shops' capacities are not confirmed and may differ.
- **Choices:** A. Hard-code one capacity in the application. B. Store capacity per shop in the database and let an authorised manager update it.
- **Decision and reason:** Choose B because different shops may have different staffing and packing capacity. A change can be made without editing application code.
- **What it costs us:** The system needs a shops table, validation and an authorised update process. Incorrect settings could overbook a shop or reject valid bookings, so changes need review and an audit record.
- **When to review:** Review when Rosa confirms whether the unit is orders or bags, and whenever staffing or shop operations change.

### Decision 3: Lock status checks after five incorrect PIN attempts for 10 minutes

- **Situation:** A person who knows an order reference should not be able to guess the PIN and view the order.
- **Choices:** A. Use a longer PIN without a temporary lock. B. Use the proposed four-digit PIN with a temporary lock after five consecutive failures.
- **Decision and reason:** Choose B as an initial control because it slows repeated guessing and is straightforward to explain and test. It must be combined with salted PIN hashing, generic error messages and monitoring.
- **What it costs us:** A genuine customer can be locked out after mistyping the PIN. Someone else who knows the order reference could deliberately cause a lock. This is an availability cost, and the lock is not complete security on its own.
- **When to review:** Review lockout frequency and suspicious attempts. If deliberate lockouts occur, consider per-source throttling, a longer PIN or a safe recovery process.

## Test plan

The most dangerous failures are tested first.

| What can go wrong | Who is affected / severity | Test | Automatic? |
|---|---|---|---|
| An unsafe replacement is confirmed without customer approval or allergy information is hidden | Customer with allergy; critical | Add an allergy note, propose a replacement and attempt confirmation while response is pending or declined. Confirm the change is blocked and the allergy note is visible to the packer. | Yes |
| A ready message is sent before the shop marks the order ready | Customer makes a wasted journey; high | Keep an order open and run the notification check. Confirm no ready message is sent. Mark it ready and confirm the message is then sent. | Yes |
| A seventh order is accepted into a full Mill Street slot | Packers and customers; high | Book six orders for the same shop/date/time and attempt a seventh. Confirm rejection and offer of another slot. | Yes |
| Station accepts a collection after its cutoff | Customer may arrive after closing; medium | Test 18:00 and 18:01. Confirm 18:00 is accepted if capacity exists and 18:01 is rejected. | Yes |

Also test that five consecutive incorrect PIN attempts cause a 10-minute lock, and that a correct PIN cannot bypass the lock before it expires.

## Method of work

Kofi is the only developer described in the release notes and works part-time. Releases are copied manually on Sunday night. Problems have occurred suddenly on Monday mornings, so urgent support cannot always wait for a planned sprint.

I would use **Kanban**. It makes work visible, allows Kofi to limit work in progress and lets him prioritise an unexpected outage or defect immediately. A simple board can use To do, In progress, Review and Done, with production incidents prioritised.

**Scrum** is a reasonable alternative because sprint planning and reviews create regular goals and help Rosa see what is expected. However, fixed sprint commitments can be disrupted by sudden incidents and are harder to maintain with one part-time developer.

Kanban's disadvantage is less fixed structure and potentially less predictable delivery dates. Kofi should limit work in progress to **two active tasks at a time**: one being worked on and one awaiting review/testing. New work waits until one is finished, except a genuine production incident, which is prioritised and recorded. The exact weekly hours are not stated in the case notes, so they should be confirmed rather than invented.

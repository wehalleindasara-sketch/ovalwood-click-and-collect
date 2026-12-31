# Design

## Architecture

```mermaid
flowchart LR
  customer[Customer, phone] -->|HTTPS: order details, collection date and time, replacement choices| app[Flask app]
  packer[Packer, shop tablet] -->|HTTPS: view orders and update ready status| app
  app -->|SQL: save and retrieve orders and items| db[(Database)]
  app -->|HTTPS/API: order confirmation and ready messages| messages[Message service]
  app -->|Health checks, errors and performance metrics| monitoring[Monitoring]
```

## Data model

| Table | Field | Type | Why do we need it? Is it personal data? |
|---|---|---|---|
| orders | number | INTEGER | Identifies the order; not personal data by itself |
| orders | shop | TEXT | Identifies the shop handling the order |
| orders | email | TEXT | Sends order messages; personal data |
| orders | time | TEXT | Stores the collection time |
| orders | collection_date | TEXT (date) | Distinguishes the same collection time on different days |
| orders | status | TEXT | Records whether the order is open, ready or collected |
| orders | collected_at | TEXT (date and time, nullable) | Records when collection happened and starts the email-retention period |
| orders | pin_hash | TEXT | Stores a protected version of the customer's PIN, not the plain PIN |
| orders | wrong_tries | INTEGER | Counts incorrect PIN attempts |
| orders | locked_until | TEXT (date and time, nullable) | Records when status checks can resume after a lock |
| shops | shop | TEXT | Identifies each shop |
| shops | capacity | INTEGER | Stores the provisional number of orders a shop can handle in a 30-minute collection period |
| shops | last_collection_time | TEXT | Stores the latest collection time allowed at each shop |
| items | number | INTEGER | Links an item to its order |
| items | name | TEXT | Identifies the product |
| items | quantity | INTEGER | Records how many units were ordered |
| items | unit_price_pence | INTEGER | Copies the price in pence on the order date, so old order prices do not change |
| items | replacement_suggested | TEXT (nullable) | Records the product the packer proposes as a replacement; blank means no suggestion |
| items | replacement_response | TEXT (nullable) | Records the customer's answer: pending, approved or declined; blank means no answer has been requested yet |

**Capacity note:** Mill Street's known capacity is six orders per 30-minute period. Until Rosa confirms the other shops' capacities, use a clearly marked provisional limit of six for Station, Park Road and Harbour too, and review it with Rosa. This is an assumption, not a confirmed fact.

**Email retention:** Keep the email until 30 days after `collected_at`, then delete or anonymise it unless a documented legal or support need requires longer retention. If an order is never collected, staff need a separate review rule rather than an automatic 30-day countdown.

**Price answer:** If bread cost £3.10 when the order was placed, yesterday's order should continue to show £3.10 even if today's price is £3.40. Store the historical unit price as 310 pence.

## Decision records (3)

### Decision 1: ...
- **Situation:**
- **Choices:** A ... / B ...
- **Decision, and why:**
- **What it costs us:**
- **When we look at it again:**

## Test plan

| What can go wrong | How bad? | Test | Automatic? |
|---|---|---|---|

## Method of work (M1)
- Who works on this, and for how many hours? How often do urgent calls come?
- My choice (planned, Scrum or Kanban):
- One alternative, and a **real** advantage of it:
- Why my choice is still better here:

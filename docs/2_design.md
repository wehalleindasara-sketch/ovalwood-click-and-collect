# Design

## Architecture
Which parts are there, and what travels between them? GitHub draws this block as a picture. Example, library:

```mermaid
flowchart LR
  member[Member, browser] -->|HTTPS| app[Flask app]
  app -->|SQL| db[(Database)]
```

My diagram for Ovalwood: (customer, packer, application, database, messages, monitoring ...)

## Data model
For each table: the fields, what is copied, and what is calculated.

| Table | Field | Type | Why do we need it? Is it personal data? |
|---|---|---|---|

- Is the price copied into the order? What happens to old orders if the price changes?
- Which personal data can I leave out? When is it deleted?

## Decision records (3)

### Decision 1: ...
- **Situation:**
- **Choices:** A ... / B ...
- **Decision, and why:**
- **What it costs us:**
- **When we look at it again:**

## Test plan
More tests where a fault hurts more.

| What can go wrong | How bad? | Test | Automatic? |
|---|---|---|---|

## Method of work (M1)
- Who works on this, and for how many hours? How often do urgent calls come?
- My choice (planned, Scrum or Kanban):
- One alternative, and a **real** advantage of it:
- Why my choice is still better here:

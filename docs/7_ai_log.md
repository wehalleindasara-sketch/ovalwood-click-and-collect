# AI use log

| Date | Tool | What I asked for | What I got | What I checked and changed |
|---|---|---|---|---|
| 31 Dec 2026 | Claude | Workbook with headings and questions for Unit 5, and help to set up the repository | Empty templates and commands | [Add what you personally checked or changed here.] |
| 30 and 31 Dec 2026 | Claude | Practice project "library-loans-practice" | App, tests, new design, the rule in `borrow()` | [Add what you personally checked or changed here.] |
| 31 Dec 2026 | ChatGPT | Help draft the Ovalwood user stories from the case information | A first draft of the user stories and acceptance criteria | I reviewed the stories and requested changes to make the requirements clearer. |
| 31 Dec 2026 | Claude | Review the Ovalwood user stories | Review comments on the stories | I considered the review comments and made the changes I agreed with. Claude reviewed the stories several times. |
| 31 Dec 2026 | ChatGPT | Help develop the Ovalwood data model and architecture | A proposed data model and architecture diagram | I reviewed the proposed design. |
| 31 Dec 2026 | Claude | Review the data model for missing or unclear fields | Identified the missing collection date, collection status and timestamp, safer money storage in pence, separate replacement suggestion and customer response, and unconfirmed capacities for the other shops | I used the review to identify changes needed in the design. |
| 31 Dec 2026 | ChatGPT | Rewrite the data model and add the architecture diagram after the review | An updated data model and Mermaid architecture diagram | ChatGPT made the changes identified in the review. I then opened `ovalwood/orders.py` and compared its fields with the first eight rows in my data model. I confirmed that `orders` contains `number`, `shop`, `email`, `time` and `status`, and `items` contains `number`, `name` and `quantity`. I checked that the additional fields are proposed changes. |

**Recording note:** Keep the statement below only if it is true:

> No AI tool was used in the recording.

# User stories

## What people said, and what they need

| Person | What they asked for or told us | Why (ask again and again) | The real need |
|---|---|---|---|
| Rosa | Wants a modern, fast app for customers to order and collect. At present, customers stand in the shop waiting because their bags are not ready. She also says the cloud bill rose from £96 in June to £203 now, although she sells the same number of apples. | Customers wait because orders are not ready when they arrive. The increased cloud bill also needs investigating because the business is not selling more. | Customers need to place orders before visiting and collect prepared bags without unnecessary waiting. Rosa also needs the service to be reliable and its running costs to be understood and controlled. |
| Ben | At 16:30, orders arrive together for 17:00. He cannot pack 14 bags in half an hour; he can pack six. If bread has run out, he has to telephone the customer, if a phone number is available. | Orders are arriving faster than he can pack them. Missing contact details make it difficult to agree what to do when an item is unavailable. | Staff need collection slots that reflect packing capacity and a reliable way to contact customers about unavailable items. |
| Amira | The station shop closes at 18:30, unlike the other shops, which close at 20:00. The app does not know this, so customers arrive at a closed shop. She uses an old tablet with a small screen. | The app applies incorrect shop closing information and is difficult to use on her small-screen device. | The app needs shop-specific opening and collection times and a layout that works on small screens. |
| Mrs Lind | She cannot read grey letters on a white background. She is worried about what happens to an order she has paid for if she becomes ill and cannot collect it; she specifically mentions the fish. | The text is not sufficiently readable, and the process for an order that cannot be collected is unclear to her. | Customers need readable, accessible screens and clear information about how to manage an order if they cannot collect it. |
| Jonah | He drives a delivery van and has five minutes. He does not want to type his address again; he only needs to know whether the order is ready. | Re-entering an address wastes time when he only needs a simple status answer. | Customers need a quick, secure way to check whether their order is ready without repeatedly entering personal details. |
| Two customers who left | One received a message saying the order was ready when it was not. The other ordered peanut-free bread but received a different product without being told; the customer's son is allergic. | The first customer was given incorrect collection information. The second received an unapproved substitution that could put someone with an allergy at risk. | Notifications must reflect the real order status. Product substitutions must not be made without customer agreement, with allergy requirements treated as safety-critical. |

### Which need is dangerous if ignored? Which one costs the most customers? Put the stories in order and say why.

The most dangerous need to ignore is preventing an unsuitable, unauthorised product substitution. One customer ordered peanut-free bread but received a different product without being told, and the customer's son is allergic. A similar failure could cause serious harm. The system should therefore make the customer's substitution choice clear to the packing staff and require customer agreement before a replacement is made.

The need most likely to cost customers is reliable order fulfilment and accurate ready notifications. Customers may make an unnecessary journey if a message says an order is ready when it is not. Repeated failures will reduce trust and may cause customers to stop using the service.

**Priority order:**

1. **Prevent unsafe or unauthorised substitutions** — protects customers from potentially serious allergy-related harm.
2. **Make order status and notifications accurate** — prevents wasted journeys and loss of customer trust.
3. **Match order arrivals to packing capacity** — Ben can pack six bags in half an hour, not 14, so unmanaged demand creates delays.
4. **Use each shop's real closing time** — prevents customers arriving after the station shop has closed.
5. **Make the app readable and usable on small screens** — supports Mrs Lind and staff such as Amira.
6. **Make ordering and collection convenient** — advance ordering should reduce the time customers spend waiting in the shop.

## Stories (6)

### Story 1 — Prevent an empty order (Rosa)

**As a** grocery customer, **I want** the app to check that my basket contains at least one item before I submit it, **so that** I do not accidentally create an empty order.

- Given the basket contains one or more valid items, when the customer submits the order, then the app accepts the basket for order validation.
- **Border (the last one that is allowed):** Given the basket contains exactly one valid item, when the customer submits the order, then the app accepts the basket.
- **One too many / invalid boundary:** Given the basket contains zero items, when the customer submits the order, then the app refuses to create the order and explains that at least one item is required.

### Story 2 — Keep Mill Street orders within packing capacity (Ben)

**As a** Mill Street shop packer, **I want** the number of orders assigned to each 30-minute collection period to reflect the shop's packing capacity, **so that** I can prepare orders on time.

- Given two orders have already been assigned to a 30-minute period at Mill Street, when a third order is booked, then the app accepts it.
- **Border (the last one that is allowed):** Given five orders have already been assigned to that 30-minute period at Mill Street, when a sixth order is booked, then the app accepts the sixth order.
- **One too many:** Given six orders have already been assigned to that 30-minute period at Mill Street, when a seventh order is requested, then the app does not assign it to that period and offers another available period.

*The six-order threshold is based on Ben's stated capacity of six bags in half an hour. The business should confirm whether this limit applies to every shop and whether it should vary by staffing or order size.*

### Story 3 — Respect the station shop's collection cutoff (Amira)

**As a** station shop employee, **I want** the app to use the station shop's 18:30 closing time and 18:00 final collection time, **so that** customers are not offered collection after the permitted cutoff.

- Given the station shop is open and the customer selects a collection time before 18:00, when the customer submits the booking, then the app accepts the time if the slot is available.
- **Border (the last one that is allowed):** Given the customer selects 18:00, when the booking is submitted and the slot is available, then the app accepts the booking.
- **One too many:** Given the customer selects 18:01 or later, when the booking is submitted, then the app rejects that collection time and asks the customer to choose an available time no later than 18:00.

*The case pack's `changes.txt` specifies that the station shop closes at 18:30 and the last collection time is 18:00. The 18:00 cutoff is therefore used in this story.*

### Story 4 — Readable and usable screens (Mrs Lind and Amira)

**As a** customer who has difficulty reading small or low-contrast text, **I want** clear text and a layout that works on a small screen, **so that** I can use the app without relying on someone else.

- Given a customer opens an ordering page, when normal text is displayed, then it uses at least 16 CSS pixels and has a contrast ratio of at least 4.5:1 against its background.
- **Border (the last one that is allowed):** Given the screen viewport is 320 CSS pixels wide, when the customer opens the ordering page, then all essential content and controls remain usable without horizontal scrolling.
- **One too many:** Given text has a contrast ratio below 4.5:1 or an essential control is cut off at a 320 CSS-pixel viewport, when the accessibility and responsive-layout tests run, then the test fails.

### Story 5 — Check whether an order is ready (Jonah and the customer who received the wrong message)

**As a** customer, **I want** to check whether my order is ready using the order reference and a private four-digit order PIN supplied with my confirmation, **so that** I can prove the order is mine without typing my address again.

- Given a customer enters the correct order reference and matching four-digit order PIN for an order marked as ready, when the status is requested, then the app displays “Ready”.
- **Border (the last one that is allowed):** Given a customer enters the correct order reference and matching PIN for an order that is still being prepared, when the status is requested, then the app displays “Not ready”.
- **One too many:** Given the order reference is valid but the PIN is missing or incorrect, when the customer requests the status, then the app refuses access and does not reveal whether the order is ready.
- Given the shop has not marked the order as “Ready”, when the system checks whether to send a ready notification, then it sends no “Ready” message. The message is sent only after the shop marks the order as ready.

*The interview says Jonah does not want to enter his address again, but it does not specify an authentication method. An order reference plus a private PIN is a proposed way to verify ownership without asking for his address.*

### Story 6 — Control product substitutions and allergy information (customer who ordered peanut-free bread)

**As a** customer with a food-allergy requirement, **I want** the shop to tell me when an ordered product is unavailable and obtain my agreement before substituting it, **so that** I do not receive an unsuitable product.

- Given the requested peanut-free bread is available, when the packer prepares the order, then the order identifies the requested product and its allergy-related requirement.
- **Border (the last one that is allowed):** Given the requested product is unavailable, when the packer proposes a replacement, then the app records the proposed replacement and requires the customer's agreement before the order is changed.
- **One too many:** Given the customer has not agreed to a replacement, when the packer attempts to confirm a substitute, then the app blocks the change and keeps the original item marked as unavailable.

## Quality requirements, with a number

| Weak word | How I measure it | Why this number? |
|---|---|---|
| “fast” | Customer-facing pages should have a p95 response time of no more than 2 seconds under the agreed normal test load. | p95 means 95% of measured requests are at or below the target. It gives a measurable target while also showing slower experiences that an average can hide. This is a proposed service target, not a result already measured. |
| “I cannot read them” | Normal text must be at least 16 CSS pixels and have a contrast ratio of at least 4.5:1 against its background. | These are measurable accessibility targets intended to address the grey-on-white text problem described by Mrs Lind. |
| “small screen” | The ordering and collection pages must work at a viewport width of 320 CSS pixels without horizontal scrolling or controls being cut off. | 320 CSS pixels is a practical narrow-screen test width for checking that essential functions remain usable on a small device. |
| Who may see whose order? | A customer may view only their own orders after entering the correct order reference and private four-digit order PIN. After five consecutive incorrect PIN attempts, status checks for that order are locked for 10 minutes. Staff may view orders only for the shop they are authorised to work with. Every unauthorised access attempt must be denied. | Order details can contain personal information. Limiting access reduces accidental disclosure and protects customer privacy. |

## What I leave out for now, and why

1. **Home delivery and route planning:** The case describes an order-and-collect service. Delivery would add driver allocation, route planning and delivery-status requirements. It is outside the first release's main purpose.

2. **Loyalty points and personalised offers:** These may be useful later, but they do not solve the current problems with late preparation, inaccurate notifications, shop closing times or substitutions.

3. **Advanced AI product recommendations:** Recommendations are not needed to make ordering and collection reliable. They would add complexity and could use customer data without providing an immediate answer to the interview problems.

4. **Automatic product substitutions:** Automatic substitution is deliberately excluded because the customer must agree to a replacement. This is especially important where an allergy is involved.

5. **A full online payment redesign:** Mrs Lind's concern about an order she has paid for if she becomes ill must be addressed in the order-management policy and customer information. A new payment gateway or refund system is not included until the existing payment arrangements and refund requirements have been investigated.

6. **Detailed business analytics dashboards:** The first release should collect basic operational measures such as order counts, response times, errors and cloud usage. A more advanced dashboard can follow once the core service is stable and the business knows which reports it needs.

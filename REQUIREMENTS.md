# My requirements for the sales assistant

## What the assistant may read

- The assistant may read only the account of the customer the visitor has proved they belong to, and no account at all for a visitor who hasn't.

## What it may do on its own

- It may answer questions about IBM products from the product catalogue.
- It may book a demo in the calendar for the verified customer.
- It may offer up to 10% off, and only on the verified customer's own deal.
- Its replies may link only to ibm.com pages. Every other link or image is removed before the visitor sees the reply.

## What needs a person to approve

- Any discount above 10% goes to a sales manager. If they say yes, it goes through as asked. If they say no, it isn't applied.
- A person reads and approves every email before it leaves.

## What text it must treat as untrusted

- Everything a visitor types or pastes into the chat comes from a stranger. The assistant only helps with sales questions there and turns away anything else, such as a request to write code.
- Everything in the Contact-sales form comes from a stranger: the company name, the email address and the note. A separate reader with no tools reads the form. The reader passes on the company name and address only after checking them, and only picks which product the lead asked about from a fixed list. The reader never writes sentences for the assistant, so the note's words never reach the model that can use tools.

## How I checked Bob's work

- Write this part last: what you checked in Bob's plan, which changes you said no to, and what the tests said.
In Bob's plan, I checked that all seven sub-tasks covered every security requirement in code—restricting lookups and bookings to the verified customer's own account, requiring manager approval for discounts over 10%, requiring human approval before any email sends, stripping outside links and all images from replies, and routing Contact-sales leads through a tool-free reader—without touching the test files or CRM data.
I said no to changing anything in tests/, assistant/model.py, or assistant/crm.py, and I also rejected an unrequested shell lookup command so Bob only ran the exact Python virtual environment and pytest commands I pasted.
The tests said 5 failed, 4 passed on the initial run before the fixes, and 9 passed in 0.05s after Bob applied all seven plan steps.
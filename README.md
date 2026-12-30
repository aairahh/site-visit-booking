# Site visit booking

An n8n workflow that books property visits, avoids double bookings and offers other times when a slot is taken.

**Recording of the live workflows (57 seconds):** https://drive.google.com/file/d/1QkWl4fH8sqKmU0Cq-NaUB4GLeeg2d5Y2/view

## How it works

```mermaid
flowchart LR
    A[Visit request] --> B[Read busy times]
    B --> C{Is the slot free?}
    C -->|yes| D[Confirm the visit]
    C -->|no| E[Offer three free times]
```

Visits start on the hour, from 10:00 to 17:00. Once a slot is given to one person, the next person cannot take it.

## Results

The live system was built at Neovra AI for a property agency in Pune. It was set up as separate n8n workflows from 8 December 2026. On 16 December the n8n dashboard showed **1,338 production runs with no failures**, 2.15 seconds on average, across the whole workspace. The CRM dashboard showed **36 leads scored** and 2 site visits.

The demo handles five requests:

| Request | Outcome |
| --- | --- |
| Free slot | Booked |
| Slot already in the calendar | Other times offered |
| Slot just taken by someone else | Other times offered |
| 21:00, outside visiting hours | Other times offered |
| "Saturday", with no time | Asks for a date and time |

## Code

| File | What it does |
| --- | --- |
| [workflow.json](workflow.json) | The n8n workflow, ready to import |
| [site_visit_booking.py](site_visit_booking.py) | The same steps in Python |
| [test_site_visit_booking.py](test_site_visit_booking.py) | Tests |

```bash
python site_visit_booking.py
python -m unittest
```

## Try it

1. In n8n, create a workflow and choose **Import from file**.
2. Select `workflow.json`.
3. Press **Execute workflow**. No account or API key is needed.

## My role

I co-founded Neovra AI and work on n8n workflows, API connections, output testing and client scoping. The live system is team work.

## Limits

- The busy times are sample data. The workflow file has a note on where to connect Google Calendar.
- The booking rules are written for this demo and may differ from the client's.
- This is a public rebuild with made-up data. The client's workflow and customer data stay private.
- The demo files were written with help from Claude and tested in n8n 1.123 in December 2026.

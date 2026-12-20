# Community Events Hub

A human-centered, AI-assisted community event operations dashboard designed to strengthen organizational efficiency and accountability.

A concept dashboard for community outreach teams. It gives each outreach liaison one page that shows their events, budget, overdue follow-ups, partner check-ins and suggested community events.

**This is a portfolio demo.** Every organization, person, location and number in it is fictional. It runs entirely in the browser and is not connected to any real system.

## The problem

While working as an events coordinator for a healthcare organization, I saw how much of the team's time went to manual tracking:

- Event details were entered in the CRM, then retyped into a separate spreadsheet to track monthly card spend.
- No one could see budget spent and remaining in one place.
- Finding community events to attend across a large region was done by hand, one search at a time.
- Post-event follow-up depended on someone remembering to check.
- Monthly expense reports for finance were built by hand.

I identified the problem first, then designed a tool around it, so the team could spend less time chasing numbers and more time serving the community.

## What the demo shows

- **Monthly goal:** progress toward an events target, with an encouraging message.
- **At a glance:** events completed, upcoming, left to plan, card spend, funds left and overdue follow-ups.
- **My events:** a table of the month's events with status and follow-up state.
- **Action needed:** overdue follow-ups. A demo reminder button walks through the three-reminder escalation; after the third reminder, the coordinator is notified.
- **Partner follow-ups:** check-ins with community partners such as churches, senior centers and libraries.
- **Suggested events:** community events near each location that can be added to the calendar or dismissed.
- **Budget:** spent, committed and remaining against a monthly card limit, with a flag when a new event would go over.
- **New event form** with validation, **CSV export** of the month, and **Reset demo**.

## What is real and what is simulated

| Feature | In this demo |
| --- | --- |
| Buttons, form, totals, budget math, CSV export | Working, in the browser |
| Follow-up reminders and escalation | Simulated with a demo button; no emails are sent |
| Suggested events | A fixed sample list; no AI or web search runs |
| CRM, card and email integrations | Not connected; described in the design only |
| Data | Held in the page; resets on reload |

In a production build, the dashboard would read from the organization's existing CRM rather than replace it, reminders would run as CRM workflows, and card transactions would sync automatically. Any contact data about the people served would stay inside the approved CRM, under its privacy and security controls.

## Design principles

- **Build on the system people already use** rather than adding another tool.
- **Show each person only what they act on:** their events, their budget, their follow-ups.
- **Automate the reminders, not the judgment:** suggested events are reviewed by a person before anyone books.
- **Make progress visible and encouraging**, not punitive.
- **Accessible by default:** real buttons and labels, 44 px touch targets, readable contrast, and a layout that works at phone width.

## Run it

Open `index.html` in any modern browser. There is nothing to install.

## Tests

`tests/test_hub.py` drives the page in a headless browser (Playwright) and checks 20 behaviors: starting totals, the reminder escalation, logging follow-ups, adding and dismissing suggestions, form validation, over-limit flagging, CSV export, reset, and no sideways scrolling at phone width.

```
pip install playwright
playwright install chromium
python tests/test_hub.py index.html
```

All 20 checks passed on the published version, with no console errors.

## Credits

Concept, problem definition, requirements and product direction: **Renae Bennett**.

Built in collaboration with **Claude** (Anthropic), which helped turn the requirements into the interface, write the code and tests, and review the design.

## Screenshots

![Desktop view](docs/screenshot-desktop.png)

![Phone view](docs/screenshot-mobile.png)

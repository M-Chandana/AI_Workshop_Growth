# NxtWave AI Workshop Growth Challenge

A static, single-page campaign prototype for the NxtWave Growth Challenge. It promotes a free, 60-minute online workshop where final-year engineering students build a first AI project, and demonstrates how a referral-led campaign could attract registrations.

> **Prototype notice:** The challenge brief describes this as a simulation. This project is not a production registration service or an official statement of NxtWave workshop, certificate, hackathon, internship, or pre-placement-offer policies.

## Workshop campaign

- **Workshop:** Build Your First AI Project in 60 Minutes
- **Intended audience:** Final-year engineering students graduating in 2027
- **Planned event:** November 1, 2026 at 7:00 PM IST
- **Registration deadline in the app:** October 31, 2026 at 6:00 PM IST
- **Campaign target and budget:** 500 registrations and Rs 2,000

The event and registration deadline above are in the past. Update the campaign details in `index.html` before reusing the prototype for a new event.

## What’s included

- Responsive landing page and registration form with client-side validation.
- English, Hindi, Tamil, and Telugu UI translations.
- Referral codes, share links, reward milestones, leaderboards, and an organizer dashboard.
- Animated explainer with optional browser text-to-speech and captions.
- Workshop project-idea generator, project-sharing card, progress ladder, and demo certificate submission and lookup.
- Campaign materials: [growth plan](growth-plan-slides.md), [AI learning notes](ai-learning-notes.md), [video script](video-script-3min.md), and the [challenge handoff](NxtWave-Challenge-Handoff.docx).

## Run locally

There is no build step or package installation. Open `index.html` in a browser, or serve the project directory locally:

```powershell
py -m http.server 8000
```

Then visit <http://localhost:8000>. For deployment, publish the directory to any static web host. The app does not require a server to render, but some browser features and external resources may behave differently depending on the browser and hosting environment.

## Data and integrations

- Registration records and the selected UI language are stored in the browser's `localStorage` (`nw2` and `nw_lang`). They are not shared across visitors or devices.
- Organizer statistics and leaderboards are computed from records in that same browser. The demo button can add simulated sign-ups.
- Registration validation, duplicate checks, certificates, and certificate lookup are client-side demo behavior; they are not secure or independently verified.
- Backend and n8n request code is present as scaffolding but disabled. It points to an example URL and is not connected to a live database or WhatsApp service. The WhatsApp contact is also a placeholder and must be replaced before use.
- The project-idea generator depends on the Claude viewer's `sample` capability and will not work on ordinary static hosting without a replacement API.
- Explainer narration uses browser speech synthesis when a suitable voice is installed. Voice availability varies by device; captions remain available.

Do not use this prototype to collect real student information until a production backend, privacy and consent handling, server-side validation, and working integrations have been implemented and reviewed.

## Updating the prototype

Campaign settings such as the registration cap, bonus threshold, WhatsApp contact, deadline, and event start are constants near the top of the script in `index.html`. The translation logic matches English copy to translation entries, so update the corresponding translation data whenever visible English text changes. Have native speakers review translated copy before publishing.

## Project files

| File | Purpose |
| --- | --- |
| `index.html` | The single-page campaign prototype |
| `NxtWave-Challenge-Handoff.docx` | Challenge brief, implementation status, decisions, risks, and next steps |
| `growth-plan-slides.md` | Draft campaign plan |
| `ai-learning-notes.md` | AI iteration examples and reflection |
| `video-script-3min.md` | Recording guide and video script |


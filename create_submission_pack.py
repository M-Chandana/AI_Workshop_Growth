import os

slides_md = '''# NxtWave Growth Challenge: 5-Slide Growth Plan

## Slide 1: Target Audience & Placement Pain Point
* **Target Segment**: Final-year engineering students (2027 graduating batch) in Tier-2 and Tier-3 colleges across South and Central India (CSE, ECE, IT, AI/DS).
* **Core Placement Pain**: "Placement season starts in weeks, but recruiters demand practical AI experience. My resume lacks a live AI project."
* **Value Proposition**: 60-minute live hands-on workshop to build and deploy a working AI project, get a verified certificate, and unlock hackathon & internship opportunities.

---

## Slide 2: 4 Connected Channels & 500 Registration Math
* **Channel 1: College Club Coordinators (~20 clubs)**: Direct broadcast to placement & tech club WhatsApp groups (Target: 200 sign-ups).
* **Channel 2: Campus Student Ambassadors (~30 leads)**: Unique `AI60-NAME42` referral codes; top 3 earn certificates & rewards (Target: 150 sign-ups).
* **Channel 3: WhatsApp Viral Referral Loop**: Instant referral link generator for every registrant (Target: 100 sign-ups).
* **Channel 4: Targeted Social Videos (Instagram/LinkedIn)**: 3 high-impact short videos highlighting resume impact (Target: 50 sign-ups).
* **Conversion Math**: 10,000 estimated impressions @ 5% registration conversion = 500 registrations.

---

## Slide 3: 7-Day Growth Execution Sprint
* **Day 1**: Finalize landing page asset, recruit 30 campus student ambassadors.
* **Day 2**: Outreach to 20 college club leads with ready-made broadcast templates (Goal: 50 cumulative).
* **Day 3**: Ambassador leaderboard launch & initial WhatsApp viral push (Goal: 150 cumulative).
* **Day 4**: Publish Instagram & LinkedIn short videos; boost top performer (Goal: 250 cumulative).
* **Day 5**: College vs College Challenge push & referral tier unlocks (Goal: 350 cumulative).
* **Day 6**: "24 Hours Left / 80% Seats Filled" honest scarcity campaign (Goal: 450 cumulative).
* **Day 7**: Final 6-hour registration sprint & WhatsApp reminder setup (Goal: 500+ capped).

---

## Slide 4: Budget Allocation (Rs 2,000 Limit)
* **Rs 1,100 (55%)**: Top 3 Ambassador Cash & Gift Rewards (1st: Rs 600, 2nd: Rs 300, 3rd: Rs 200).
* **Rs 500 (25%)**: Social Media Boost on single highest-converting Instagram video reel.
* **Rs 400 (20%)**: Operational Reserve (WhatsApp n8n webhook API tooling & promotional poster templates).
* **Cost Per Acquisition (CPA)**: Rs 4 per registered engineering student.

---

## Slide 5: Intent to Ship, Localisation & Growth Engine
* **Multilingual Localization**: Native support for English, Hindi, Tamil, and Telugu to break regional barriers in tier-2/3 colleges.
* **True Scarcity Mechanics**: Strict hard cap of 500 seats with real-time seat counter and deadline countdown.
* **Zero-Spam Trust Model**: Transparent career progression wording ("can be considered based on performance") to preserve NxtWave brand trust.
'''

script_md = '''# 3-Minute Video Screenplay & Recording Guide

## Video Overview
* **Title**: NxtWave Growth Challenge Round 1 - AI Project Workshop Campaign Engine
* **Duration**: Exactly 3 Minutes (180 Seconds)
* **Speaker**: Campaign Lead (Screen Recording + Voiceover)

---

## Scene Breakdown & Script

### Scene 1: Problem & Hero Hook (0:00 - 0:30)
* **Visual**: Screen capture scrolling down the Hero section of `ai-workshop-v2.html`, highlighting the 60-minute clock, countdown timer, and seat progress bar.
* **Voiceover**: 
  > "Placement season is here for the 2027 batch, but final-year engineering students face a major hurdle: recruiters want live AI projects, not just theory. Our campaign 'Build Your First AI Project in 60 Minutes' solves this exact pain point. We created a high-converting, single-file web application with zero friction and honest scarcity."

### Scene 2: Interactive Multilingual Demo & Explainer Video (0:30 - 1:15)
* **Visual**: Click language switcher (English -> Hindi -> Tamil -> Telugu). Show Asha & Bolt animated explainer playing with synchronized captions and voice synthesis.
* **Voiceover**: 
  > "To reach tier-2 and tier-3 colleges across South and Central India, the entire platform instantly translates across English, Hindi, Tamil, and Telugu. The integrated 90-second animated video features Asha and Bolt, using speech-driven scene timing so visuals and narration never drift apart."

### Scene 3: Viral Referral Engine & Student Project Card (1:15 - 2:00)
* **Visual**: Fill out registration form with sample student data. Show instant transition to the success panel, generating unique referral code `AI60-ANANYA42`, progress ladder, and the Canvas 'My AI Project Card'.
* **Voiceover**: 
  > "Registration takes under 15 seconds with strict 10-digit Indian phone and 2027 graduation validation. Upon registering, students get an instant viral referral code, unlocking project ideas and resume reviews. They also receive an auto-generated 'My AI Project Card' for one-tap WhatsApp sharing."

### Scene 4: Organizer Dashboard & Backend Data Model (2:00 - 2:30)
* **Visual**: Click 'Organizer View'. Display real-time stats (Total Sign-ups, Referral Share, College Breakdown, Sign-ups by Channel `?src=`, and Language Choice distribution).
* **Voiceover**: 
  > "For organizers, the live dashboard tracks growth across channels—WhatsApp, email, campus clubs, and Instagram—using custom source tags. The backend architecture supports Supabase, Firebase, or n8n webhooks to trigger automated 24-hour, 1-hour, and 10-minute WhatsApp reminders in the student's chosen language."

### Scene 5: Project Submission, Certificate Verification & Closing (2:30 - 3:00)
* **Visual**: Demonstrate Project Link submission, certificate generation with unique ID (`NW-2026-NAME-AI60`), and the live Certificate Verifier modal.
* **Voiceover**: 
  > "Post-workshop, students submit their project links to issue a verified NxtWave Certificate of Completion. With a focused budget of Rs 2,000 spent on ambassador rewards and social boosting, this campaign turns registrants into active advocates. Thank you!"
'''

notes_md = '''# AI Learning Notes & Reflection Document

## 1. AI Prompting Iterations (Examples)

### Example 1: Campaign Channel Strategy & Budget
* **What I Asked**: "Help me plan a 7-day marketing campaign to get 500 final-year engineering students to register for a free live AI workshop with a budget of Rs 2,000."
* **What AI Suggested**: Run Meta & Instagram ads (Rs 1,500), send mass cold emails, host a cash giveaway.
* **What I Changed**: Dropped paid Meta ads and cash giveaways. Rs 2,000 is too small for paid ad algorithms to optimize. Replaced with organic college club coordinators, student ambassador referral loops, and WhatsApp sharing.

### Example 2: Landing Page & Referral Mechanics
* **What I Asked**: "Build an HTML landing page for workshop registration with referral tracking."
* **What AI Suggested**: A standard static web form storing data in global arrays.
* **What I Changed**: Built a complete single-file web app with strict client-side validation (10-digit mobile, 2027 year restriction), client/server duplicate checking, dynamic leaderboards, progress ladders, canvas card generator, and `localStorage` / backend persistence.

### Example 3: Multilingual Voice & Audio Drift
* **What I Asked**: "How do I make an animated explainer video in 4 languages where voice synthesis doesn't drift from text?"
* **What AI Suggested**: Set fixed `setInterval` delays per scene (e.g. 5 seconds per scene).
* **What I Changed**: Implemented speech-driven event triggers where scene advancement is fired by the SpeechSynthesis `onend` event or Web Audio acoustic tone synthesizer fallback, guaranteeing visual-audio synchronization across devices.

---

## 2. Reflection Answers

### What Changed Between First Idea and Final Implementation?
* **First Idea**: A simple static HTML landing page with a sign-up form and basic text details.
* **Final Implementation**: A full viral growth engine featuring:
  1. Multilingual UI (English, Hindi, Tamil, Telugu) with full text-node translation.
  2. 90-second animated story explainer with Asha and Bolt characters.
  3. Dynamic referral engine with instant code generator (`AI60-NAME42`), reward tiers, and leaderboards.
  4. Real-time Organizer View tracking channel attribution (`?src=`) and language preferences.
  5. HTML5 Canvas "My AI Project Card" generator and 5-stage student progress ladder.
  6. Verified Certificate issuance and search/lookup system.

### What Would Be Improved with 24 More Hours?
1. **Live Backend Integration**: Connect a production Supabase database with Row Level Security (RLS) and real-time WebSockets.
2. **Automated WhatsApp Webhook**: Set up an active n8n workflow connecting WhatsApp Business API (WATI/Interakt) for instant 2-way confirmation and reminder messages.
3. **Pre-Rendered Audio Streams**: Host pre-recorded MP3 audio files generated via ElevenLabs for all 7 scenes in Hindi, Tamil, and Telugu to bypass device TTS voice limitations.
4. **Automated Project Code Evaluation**: Integrate GitHub API webhook to automatically verify submitted repository links and check code commit timestamps.

### What AI Suggested That Was Deliberately Rejected & Why?
1. **Paid Meta/Facebook Ads**: Rejected because Rs 2,000 budget would yield high CPA due to learning phase costs. Organic peer referrals achieve much higher trust and conversion.
2. **Cash & Gift Card Giveaways**: Rejected because cash prizes attract spammers who sign up without attending the workshop.
3. **Fake Urgency Messages ("Only 3 seats left!")**: Rejected to maintain brand integrity. Used true scarcity with a transparent 500 hard seat cap instead.
4. **Guaranteed Job / PPO Claims**: Rejected to avoid false promises. Formulated clear disclaimers stating internships and PPOs "can be considered based on performance and NxtWave selection."
'''

with open('growth-plan-slides.md', 'w', encoding='utf-8') as f:
    f.write(slides_md)

with open('video-script-3min.md', 'w', encoding='utf-8') as f:
    f.write(script_md)

with open('ai-learning-notes.md', 'w', encoding='utf-8') as f:
    f.write(notes_md)

print('Submission pack markdown files created successfully.')

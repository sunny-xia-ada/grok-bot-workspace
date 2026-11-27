# Grok Bot project notes (for a resume)

> First draft: 2026-11-15 (America/Los_Angeles). Everything below was checked against files on the box, the repos, and the live pages. No metrics, user counts, or results that have not actually happened were invented.
> Notes for Yidan and the "please confirm" questions are at the end. The English section above that can be edited and pasted into a resume.

---

## 1. Project overview (background)

This is a personal AI fashion-life system you started in January 2026 and brought together as a complete ecosystem in October–November. As product owner and decision-maker, you directed 7 specialized Grok Bots (a PM coordinator, digital wardrobe, Seattle events radar, K-pop tracker, review diary, clothing resale, and a data warehouse) to design and ship it.

The wardrobe inventory comes from Musinsa and Lewkin order emails: 375 items (303 shipped and eligible for recommendations). Each morning around 7:30 AM PT, the system combines the Outlook calendar, confirmed events-radar plans, and the weather forecast, then generates outfits using 10 occasion rules (Power Jazz, Jazz Funk, Hip-hop, choreography, K-pop class, Heels, online/other, social, concert, club). K-pop dance classes also draw on stage looks for the matching song.

Recommendations appear in "Yidan’s Pink Wardrobe," a web app you can add to the iPhone home screen. You can tap "Adopt" or "Try another look," or log an outfit with a photo; data is written back to the warehouse through a Vercel API. Every outbound message, listing, purchase, deletion, or overwrite must be confirmed by you first.

Companions include a weekly Seattle Events Radar (dance classes, AI events, seasonal events, and concerts), a Seattle-area K-pop tracker (tours, comebacks, stages, and idol closets), and an encrypted data-warehouse viewer. The resale app and a list of 40 candidates are built, but the live catalog is empty, and the wear log and four weekly KPIs do not yet have values — do not present those as shipped results on a resume.

---

## 2. Resume-ready English

### Personal AI Fashion-Life System

**Multi-agent wardrobe, events, and style platform**  
Seattle, WA · [Please confirm dates. Suggestion: Oct 2026 – Present. If you include the earliest K-pop tracker work, use Jan 2026 – Present.]

Built a personal, in-production system that turns a digitized wardrobe, Outlook calendar, local events, and K-pop stage references into daily outfit recommendations on an iPhone home-screen app, with human approval required before any outbound message, listing, purchase, or destructive data change.

**Tech:** Python; vanilla HTML/CSS/JavaScript (no frontend framework); GitHub Pages; GitHub Actions; Vercel Serverless Functions (Node.js); Vercel Blob; Microsoft Graph (Outlook Calendar); Open-Meteo; Excel as system of record; PBKDF2 + AES-GCM encrypted static PWA; Web Push (VAPID)

**Optional links (public):**
- Wardrobe PWA: https://sunny-xia-ada.github.io/wardrobe/
- Seattle Events Radar: https://sunny-xia-ada.github.io/seattle-events/
- K-pop Tracker: https://yidan-kpop-tracker.vercel.app/
- GitHub: [sunny-xia-ada/wardrobe](https://github.com/sunny-xia-ada/wardrobe), [sunny-xia-ada/seattle-events](https://github.com/sunny-xia-ada/seattle-events), [sunny-xia-ada/yidan-kpop-tracker](https://github.com/sunny-xia-ada/yidan-kpop-tracker)

*Do not put the data-warehouse, resale site, or feedback API URLs on a public resume (they use access keys or encryption, and the resale catalog is empty).*

### Full bullets (pick 4–6)

- Designed and directed a 7-agent system (PM coordinator, digital wardrobe, Seattle events radar, K-pop tracker, outfit review, resale, and a central data warehouse) with a documented closed-loop workflow and a single system of record; each bot has a bounded role, and the coordinator handles tasking and data handoffs rather than storing data itself.
- Built a daily 7:30 AM PT recommendation pipeline that merges Microsoft Graph / Outlook calendar events (plus manual iPhone/iCloud items) with confirmed radar events and an Open-Meteo forecast, then applies 10 occasion-specific style rules (dance-class styles, social, concert, club) and optional song-level K-pop stage references; user-locked outfits are preserved across refreshes, and no item is repeated on the page.
- Shipped an installable iOS home-screen PWA (GitHub Pages) for daily outfit cards—accept, shuffle a new look, or photo-log what was worn—with a version-file auto-update checker so the app reloads when a new build is published, plus a Vercel serverless feedback API that allowlists valid recommendation IDs, enforces CORS and rate limits, stores submissions in a private Blob store, and syncs results back to the warehouse.
- Digitized a 375-item wardrobe catalog from Musinsa and Lewkin order emails (303 shipped items eligible for recommendations; 13 categories) and designed a 7-sheet Excel warehouse (recommendations, wear log, resale, interventions, weekly KPIs, and metric definitions) with a password-protected PWA viewer that decrypts data in the browser (PBKDF2-SHA256 + AES-GCM).
- Specified a human-in-the-loop control model: no outbound messages, marketplace listings, purchases, or deletes/overwrites proceed without explicit confirmation; also defined four weekly KPIs (recommendation adoption rate, wardrobe utilization, resale net proceeds, and human interventions) with formulas in the warehouse — measured values are not yet populated, so do not cite rates or dollar amounts.
- Launched companion products still in active use: a weekly Seattle events digest PWA (dance studios, AI meetups, seasonal events, and concerts — e.g. 40 events in the Nov 12–20, 2026 edition, with list/calendar views and optional Web Push) and a Seattle-area K-pop tracker (66 announced comebacks, 9 upcoming and 8 past regional tours, 33 idol-closet looks, 36 stage looks, plus .ics downloads, Outlook calendar deep links, and on-sale reminders).

### Shorter version (2–3 bullets)

- Designed a 7-agent personal fashion-life system that turns a 375-item wardrobe, Outlook calendar, local events, and K-pop stage references into daily, occasion-ruled outfit recommendations on an iPhone home-screen PWA.
- Built the end-to-end pipeline and products: a 7:30 AM PT refresh (calendar + events radar + weather + 10 style rules), a GitHub Pages PWA with accept/shuffle/photo feedback, and a Vercel serverless API with allowlisted IDs, rate limits, and private Blob storage.
- Centralized data in a 7-sheet Excel warehouse with an encrypted browser PWA viewer, and required explicit confirmation before any outbound message, listing, purchase, or destructive data change.

---

## 3. Optional per-sub-project bullets

If you have more resume space, or want one of these as its own project, you can use the bullets below (still limited to verified facts).

### Digital wardrobe PWA (Yidan’s Pink Wardrobe)

- Inventories 375 garments and accessories parsed from Musinsa (240) and Lewkin (135) order emails; recommendation pools use shipped items only (303).
- Live at https://sunny-xia-ada.github.io/wardrobe/ (public GitHub Pages PWA, first published Nov 3, 2026); current production skin is a "closet hanger" design (go-live Nov 15, 2026, after user sign-off).
- Daily refresh at 7:30 AM PT publishes a main look plus alternatives per upcoming calendar event; 10 occasion rules encode fit and garment constraints (e.g. no leggings or other athletic bottoms for social events; flashier scoring for concerts and clubbing; Jazz Funk = fitted top + loose jeans; Hip-hop = loose tops only).
- Home-screen app auto-checks `version.json` on load, on resume, and every 3 minutes, then cache-busts to the new build; supports Adopt / Try another look and private photo upload (photo-entered items stay off the public page).

### Outfit feedback API

- Vercel serverless app (`yidan-outfit-feedback`, Node.js, region pdx1) with a private Vercel Blob store.
- `POST /api/click` accepts only allowlisted recommendation IDs, scoped CORS (GitHub Pages origin), API-key auth, idempotent click IDs, and in-memory rate limits; shuffle IDs are re-derived and validated server-side from per-event item pools.
- Also accepts private outfit photos; a sync job writes clicks and photos into the warehouse without inventing adoption outcomes.

### Data warehouse and viewer

- System of record: `fashion-system.xlsx` with 7 sheets — Notes, Resale inventory and sales, Outfit recommendations, Wear log, Intervention log, Weekly KPIs, and Metric definitions.
- As of Nov 15, 2026: 65 recommendation rows have been synced into Outfit recommendations; wear log, resale sales, intervention log, and weekly KPI values are still empty (headers/formulas only). Do not claim adoption or utilization rates.
- Password-protected static PWA at https://yidan-data.vercel.app (not for a public resume): payload is `data.enc.json`, decrypted client-side with PBKDF2-SHA256 + AES-GCM; production responses send `X-Robots-Tag: noindex, nofollow`.

### Seattle Events Radar

- Weekly digest PWA at https://sunny-xia-ada.github.io/seattle-events/ (repo created Oct 2026); latest published edition covers Nov 12–20, 2026 and lists 40 events (22 dance classes, 8 AI events, 7 seasonal events, 3 K-pop concerts).
- Sources include studio schedules (Coffee Dance, Tina’s, PopRox / Momence exports) plus local event pages (Luma, Meetup, Showbox, etc.); confirmed vs. candidate status is handed to the wardrobe pipeline as JSON.
- Features: list/calendar toggle, clash flags against the personal calendar, home-screen install, an auto-refresh checker, and optional iOS Web Push via a GitHub Actions sender (VAPID). Treat Web Push as a built capability, not a measured notification program, unless you want to confirm usage.

### K-pop Tracker

- Seattle-region fan site (Seattle, Tacoma, Eastside and nearby venues): tours, announced comebacks, stage recaps, and an idol-closet lookbook. Live at https://yidan-kpop-tracker.vercel.app/ (vanilla HTML/JS static site, data in JSON, Vercel).
- Current data (as of the Nov 12, 2026 content update): 66 announced comebacks, 9 upcoming and 8 past area tours, 33 closet looks, 36 stage looks (23 in the past-month section, 13 in the past-three-months section), plus a 10-account blogger allowlist.
- Build step generates per-show `.ics` files (America/Los_Angeles VTIMEZONE, venue, ticket URL, optional on-sale alarms) and Outlook web compose deep links; on-sale times are included only when verified from official sources.
- Feeds a song-vibe file used by the wardrobe daily refresh so K-pop / choreo classes can be biased toward a named member’s stage look (e.g. IVE classes use Jang Wonyoung only).
- Earlier prototype: a Jan 2026 Python comeback/tour dashboard at [sunny-xia-ada/kpop-come-back-trackers](https://github.com/sunny-xia-ada/kpop-come-back-trackers); the current product is the Nov 2026 rebuild.

### Resale PWA — use carefully

- Installable PWA with in-app camera capture, key-in-URL access control, and a Vercel serverless + private Blob inbox for photo submissions; live app exists at a private URL (do not list on a public resume).
- 40 resale candidates have been identified from the wardrobe (near-duplicates / idle items). The live catalog is currently empty (`items: []` as of Nov 15, 2026). No listings, sales, or net-proceeds figures should appear on the resume until that changes.

### Outfit review diary

- Schema and sync path exist (wear log CSV, photo-to-wear matching, adoption fields including "self-chosen" when a self-photo is logged instead of the recommended look). The wear log file is still headers only. Skip this as a standalone resume project until there is real usage data.

---

## 4. Questions and placeholders to confirm

1. **How should the role be written?** The code and deploys were done under your direction by a set of Grok Bots, not line-by-line by you as a "sole engineer." A honest, job-search-friendly phrasing is: *Designed and directed / product-owned a multi-agent system, implemented with specialized AI agents under my direction.* If you are applying for a pure software-engineering role, consider changing "Built" to "Designed and shipped with AI-agent implementation," or adjust further for the interviewer. Tell me the target role (product / AI PM / data / full-stack, etc.) and I can tighten the tone.
2. **How should the dates be written?** Verifiable timeline: K-pop tracker first repo from 2026-01-27; Seattle Events Radar from 2026-10-10; wardrobe Pages site from 2026-11-03; the seven-bot ecosystem and data warehouse were written down on 2026-11-04. For external use, **Oct 2026 – Present** is a good default, or **Jan 2026 – Present** if you want to count the January tracker.
3. **Project title:** Is "Personal AI Fashion-Life System" right, or would you rather lean more product, more AI-agent, or have separate English and Chinese titles?
4. **Should public links be included?** The wardrobe, events radar, and K-pop tracker sites are publicly reachable. The data warehouse, resale app, and feedback API should not be listed.
5. **Numbers not to cite (unless real values exist later):**
   - Recommendation adoption rate, wardrobe utilization, resale net proceeds, and human-intervention counts (the weekly-report formulas exist, but the values are empty)
   - Wear counts, items sold, and sale amounts (the resale catalog is 0; the wear log is empty)
   - User counts, DAU, time saved, accuracy, and similar (this is a personal system and does not have those metrics)
   - The "3,000 synthetic inventory items" that appeared in a load test — that is test data, not the real wardrobe size
6. **Resale** should only be written as "built the app and identified 40 candidates" for now. Do not say items are already listed or that money has come back.
7. **Web Push** code and the GitHub Actions workflow exist. Confirm whether it runs reliably on your phone and whether you actually get notifications before putting it in a main bullet.
8. **A Chinese resume:** if you still want one, say so and I can produce Chinese bullets from the same facts (section 2 is for an English resume).

---

## 5. Verified key numbers (for reference; no need to paste this table into a resume)

| Item | Number | Source (as of 2026-11-15 PT) |
|---|---|---|
| Specialized bots | 7 (coordinator + 5 stage agents + data warehouse) | `ECOSYSTEM.md` |
| Wardrobe inventory | 375 items (Musinsa 240, Lewkin 135); 303 shipped, 14 returned, 2 canceled, 56 ordered with no shipping email | `wardrobe/inventory.csv` |
| Occasion rules | 10: powerjazz, jazzfunk, hiphop, choreo, kpop, heels, online, social, concert, club | `wardrobe/pools.py` |
| Warehouse sheets | 7; Outfit recommendations has 65 rows (including historical archives); other business sheets have no data rows yet | `fashion-system.xlsx` |
| Resale candidates / listed | 40 / 0 | `resale_candidates.csv`; live `items.json` |
| Current events-radar edition | 40 events (22 dance classes, 8 AI, 7 seasonal, 3 K-pop concerts), window 11/12–11/20 | live `seattle-events` page |
| K-pop tracker | 66 comebacks, 9 upcoming tours, 8 past tours, 33 closet looks, 36 stage looks | `yidan-kpop-tracker/data/*.json` |
| Public sites | Wardrobe, events radar, and K-pop tracker all returned HTTP 200 | live check on 2026-11-15 |

Daily refresh logs, allowlist generation, Vercel deploys, and GitHub Pages publish steps are documented in `/workspace/data/flow/daily_outfit_refresh.md` and each project’s maintenance notes, so they are not repeated here.

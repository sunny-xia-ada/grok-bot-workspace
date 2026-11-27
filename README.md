# Grok Bot Workspace (code and design)

This is the **public** code and design from Yidan’s personal AI fashion-life system, built with Grok Bot.

The repository does not include secrets, wardrobe inventory, order emails, raw Outlook calendars, home addresses, or wear logs. The live wardrobe app, Seattle events radar, and K-pop tracker are already published at:

- Wardrobe app: https://sunny-xia-ada.github.io/wardrobe/
- Seattle Events Radar: https://sunny-xia-ada.github.io/seattle-events/
- K-pop tracker: https://yidan-kpop-tracker.vercel.app/

## What’s in each folder

### `outfit-feedback/`
Outfit-feedback API (Vercel Serverless). "Adopt" and "Try another look" taps from the wardrobe app are written here. Keys are configured with environment variables and are not in this repo.

### `resale-site/`
Source and UI screenshots for the clothing-resale PWA. Access keys also live in environment variables.

### `webpush-draft/`
A Web Push draft for the events radar: the front-end subscription script, a service worker, and a sample GitHub Actions sender. The VAPID private key used for sending belongs only in GitHub Secrets.

### `radar-new/` and `radar-ui/`
Newer generators, styles, and calendar UI for the Seattle Events Radar. Weekly preview exports from `radar-new/` are not included.

### `design-mockups/`
Design iterations for the wardrobe app (generators, icons, notes). Screenshots that showed a personal calendar or a friend’s birthday, and HTML snapshots that embedded calendar or inventory data, are not included.

### `wardrobe-src/`
Build scripts and front-end source (templates, styles, icons) for "Yidan’s Pink Wardrobe." Inventory tables, raw order emails, and item photos are not included.

### `data/viewer-app/`
Front-end source and the build script for the encrypted data-warehouse viewer. The password and the encrypted data file are not in this repo.

### `data/flow/` and `data/misc/`
Python and shell scripts for daily sync, calendar cleanup, outfit recommendations, and the data catalog. The scripts read local data files that are not in this repository.

### `audit/`
A small static page for visual review of outfit references.

### `ics/`
A calendar file for the public event SEOULFUL SEATTLE Vol.4.

### `resume/`
A project write-up you can edit and paste into a resume.

### `share/`
A diagram of how the system fits together.

### Repository root
Events-radar generator scripts (`.py` / `.js`) and UI preview images. The previews show the public events list, not a private calendar.

## How to use this

Most scripts were originally run from a local workspace, so paths may still say `/workspace/...`. To reuse them, update the paths and supply your own data files and environment variables (for example `APP_KEY`, `ADMIN_KEY`, and VAPID keys). Do not commit secrets to git.

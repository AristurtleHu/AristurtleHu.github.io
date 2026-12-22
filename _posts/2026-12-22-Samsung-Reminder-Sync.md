---
title: 'Samsung Reminder to Google Calendar Sync'
date: 2026-12-22
permalink: /posts/Samsung-Reminder-to-Google-Calendar-Sync/
categories: [Blog]
github: https://github.com/AristurtleHu/Samsung-Reminder-Sync
tags:
  - Samsung Reminder
  - Google Calendar
  - Node.js
  - Automation
  - Windows
---

Sync Samsung Reminders to Google Calendar with two dependency-free Node scripts.

Code and full documentation: **[AristurtleHu/Samsung-Reminder-Sync](https://github.com/AristurtleHu/Samsung-Reminder-Sync)**. This is the short version of how to use it.

## What It Does

- `export.mjs` uses the credential already held by Samsung Internet for its signed calendar extension to fetch reminders from Samsung Cloud, then writes `out/reminders.json`, `out/reminders.raw.json`, and an importable `out/samsung-reminders.ics`
- `sync-to-gcal.mjs` mirrors those reminders into a dedicated Google calendar (`Todo` by default): creates new events, updates changed ones, deletes events whose reminder disappeared, and skips unchanged ones using a local state file
- Completed reminders get a `✓ ` prefix and are shown in grey; checklists and notes go into the event description; recurring reminders carry an `RRULE`
- Uses a dedicated Chrome profile and browser session cookies instead of an OAuth client; a Google Calendar API key is read from `GOOGLE_API_KEY`

## Requirements

- **Windows** with Node.js 22+ (no `npm install` needed; only built-in modules)
- **Samsung Internet for Windows**, signed in to the Samsung account that has your reminders
- **Google Chrome**, plus a one-time Google login in the script's dedicated profile
- A **Google Calendar API key** (enable the Google Calendar API in Google Cloud and pass it via `GOOGLE_API_KEY`, or `--api-key`)

## Quick Start

```bash
# 0. Provide the Google Calendar API key once per shell (PowerShell: $env:GOOGLE_API_KEY = "...")
export GOOGLE_API_KEY="your-key"

# 1. One-time Google login (use the dedicated Chrome window and tick "remember this device")
node sync-to-gcal.mjs --login

# 2. Try the pipeline with the bundled fake reminders (read-only)
node sync-to-gcal.mjs --data ./fake-reminders.json --dry-run

# 3. Real sync: export Samsung Reminders, then push changes to Google Calendar
node export.mjs && node sync-to-gcal.mjs

# 4. Offline self-tests
node export.mjs --self-test
node sync-to-gcal.mjs --self-test
```

For a schedule, point Task Scheduler or cron at `node export.mjs && node sync-to-gcal.mjs` in the project directory. If the Google session expires (HTTP 401), run `node sync-to-gcal.mjs --login` again and tick "remember this device".

## Notes

- **Close Samsung Internet** before running `export.mjs`; it launches its own hidden instance on a debugging port using the existing profile.
- **Generated files contain real data.** `out/reminders*.json` and `out/samsung-reminders.ics` contain your actual reminders, and `.gcal-chrome-profile/` contains Google session cookies. They are listed in `.gitignore`; never commit them. Use `--data ./fake-reminders.json` for testing.
- Deleting a reminder in Samsung removes the matching Google event on the next sync; use `--no-delete` if you want to keep events.

Options, troubleshooting, and full usage details are in the [README](https://github.com/AristurtleHu/Samsung-Reminder-Sync#readme).

# RailWChiefBot

A bilingual (Persian/English) Telegram rail-travel information bot.

## Features in this starter version
- Persian and English menu
- General travel, ticket-booking, route, Van-trip and travel-rules guidance
- Optional forwarding of user messages to an administrator

## Environment variables
Set these in the hosting service's Environment Variables / Secrets section:

- `TELEGRAM_BOT_TOKEN` — token from BotFather (keep it secret)
- `ADMIN_TELEGRAM_ID` — optional numeric Telegram user ID for message forwarding

## Run locally
```bash
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="your-token"
python main.py
```

## Deploy
Use a Background Worker with start command:
```bash
python main.py
```

This starter does not yet use an AI API or live railway timetable data. Its answers are general guidance; verify schedules, prices, border rules and ticket conditions with official operators before travel.

# Audi Hunter

Audi Hunter is a Python Telegram bot that watches public RSS or Atom feeds for
new Audi listings and sends matching results to the Telegram chat that added
each feed. It stores feeds, filters, and seen listings in a local SQLite
database so a restart does not resend old listings.

## Start the bot

1. Create a bot with [@BotFather](https://t.me/BotFather) and save its token as
   the Replit Secret `TELEGRAM_BOT_TOKEN`.
2. Start the **Audi Hunter Bot** workflow.
3. Open the bot in Telegram and send `/start`.
4. Add a public RSS or Atom search URL with `/addfeed <URL>`.

The feed should already search for Audi listings. On the first check, Audi
Hunter records the current results as a baseline and does not send old
listings. It checks feeds every five minutes afterward.

## Telegram commands

| Command | What it does |
| --- | --- |
| `/start` | Enable monitoring in this chat and show setup guidance |
| `/addfeed <URL>` | Add a public RSS or Atom feed |
| `/feeds` | List this chat's feeds and recent feed errors |
| `/removefeed <ID>` | Remove a feed by its ID |
| `/models` | Show the current listing keywords |
| `/setmodels Audi A4, Q5` | Match any of the comma-separated keywords |
| `/price` | Show the current price range |
| `/price 5000 25000` | Set minimum and maximum prices in EUR |
| `/price off 25000` | Set only a maximum |
| `/price off off` | Clear both price limits |
| `/years` | Show the current year range |
| `/years 2013 2017` | Only alert for vehicles from 2013 through 2017 |
| `/years off` | Clear the year filter |
| `/status` | Show monitoring status |
| `/pause` | Pause alerts for this chat |
| `/resume` | Resume alerts for this chat |
| `/help` | Show available commands |

Feeds and filters are separate for each Telegram chat. Up to 20 feeds can be
added per chat. A listing with no detectable price is still sent when a price
filter is enabled. When a year filter is enabled, listings without a detectable
vehicle year are excluded.

## Run manually

```sh
uv run python audi_hunter/bot.py
```

The bot needs an internet-accessible feed URL. Feed redirects are not followed;
if a feed redirects, add its final URL instead. Private or local network
addresses are blocked.

## Data and configuration

- Secret: `TELEGRAM_BOT_TOKEN` (set in Replit Secrets; never put it in a file).
- SQLite database: `audi_hunter/data/audi_hunter.sqlite3`.
- Poll interval: 5 minutes (`POLL_INTERVAL_SECONDS` in `bot.py`).
- Maximum feed size: 2 MB; maximum 20 feeds per chat.

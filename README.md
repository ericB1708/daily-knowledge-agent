# Daily Knowledge Agent 

Welcome to the **Daily Knowledge Agent**! This is a Python-based Telegram bot designed to send you scheduled, daily doses of knowledge directly to your smartphone. 

Whether you want to learn about "How photosynthesis works" (Natural Sciences), get the latest news from RSS feeds, or dive into AI-generated deep dives, this bot has you covered.

## Features

*   **Scheduled Daily Messages:** Automatically receives messages at specific times configured in the bot.
*   **Dual Sources:** 
    *   **AI-Generated Deep Dives:** Uses the Google Gemini API to generate interesting subtopics based on your predefined main themes.
    *   **RSS Feeds:** Fetches random articles from a categorized list of RSS feeds.
*   **Smart History Tracking:** The bot keeps track of previously sent topics to ensure you never get the same topic twice!
*   **Manual Commands:** You can interact with the bot directly in Telegram to manually request a Gemini-generated topic or an RSS feed article on demand.

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone 
cd REPOSITORY_NAME

```

### 2. Install dependencies

Make sure you have Python installed, then run:

```bash
pip install -r requirements.txt

```

### 3. Environment Variables (.env)

To run this project, you need to create a `.env` file in the root directory and add your secret API keys and tokens. **Never share this file or upload it to GitHub!**

Create a `.env` file and add the following:

```ini
# Your Google Gemini API Key
API_KEY="YOUR_GEMINI_API_KEY_HERE"

# Your Telegram Bot Token (from BotFather)
TOKEN="YOUR_TELEGRAM_BOT_TOKEN_HERE"

# Your personal Telegram Chat ID (where the bot should send the messages)
CHAT_ID="YOUR_CHAT_ID_HERE"

```

---

## Configuration Files

The bot uses two main JSON files to determine what topics to talk about. You can easily customize these to match your personal interests!

### 1. `themes.json` (For AI-Generated Content)

This file contains a list of broad topics. The bot will pick one randomly and ask the AI to generate a specific subtopic for it.

```json
[
  "Dinosaurier und Paläontologie",
  "Aufstrebende Programmiersprachen",
  "Körpersprache und Mikro-Mimik",
  "Alltags-Technik dekonstruiert",
  "Kognitive Verzerrungen in der Psychologie",
  "..."
]

```

### 2. `themesRss.json` (For RSS Feed News)

This file categorizes RSS feed URLs by topic. The bot will pick a random category and then fetch a random article from one of the feeds.

```json
{
  "Wissenschaft Allgemein": [
    "[https://www.spektrum.de/alias/rss/spektrum-de-rss-feed/996406](https://www.spektrum.de/alias/rss/spektrum-de-rss-feed/996406)",
    "[https://www.eurekalert.org/rss/science_news.xml](https://www.eurekalert.org/rss/science_news.xml)",
    "[https://theconversation.com/de/articles.atom](https://theconversation.com/de/articles.atom)"
  ],
  "IT und Künstliche Intelligenz": [
    "[https://www.heise.de/rss/heise-atom.xml](https://www.heise.de/rss/heise-atom.xml)",
    "[https://feeds.arstechnica.com/arstechnica/index](https://feeds.arstechnica.com/arstechnica/index)",
    "[http://export.arxiv.org/rss/cs](http://export.arxiv.org/rss/cs)",
    "[https://rss.golem.de/rss.php?feed=RSS2.0](https://rss.golem.de/rss.php?feed=RSS2.0)"
  ],
  "...": [
    "...",
  ]
}

```
## Usage

You can run this bot either directly using Python or via Docker (which is recommended for running it 24/7 on a server).

### Option 1: Using Docker Compose (Recommended)
Make sure you have Docker and Docker Compose installed. Then, simply build and start the container in detached mode (background):

```bash
docker-compose up -d --build

```

To check the logs to see if the bot is running properly:

```bash
docker-compose logs -f

```

To stop the bot:

```bash
docker-compose down

```

### Option 2: Standard Python

If you prefer to run it locally without Docker, just execute the main script:

```bash
python TelegramBot.py

```

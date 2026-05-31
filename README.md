# 🤖 HeyyBot — Telegram ChatGPT Bot

A conversational Telegram bot powered by OpenAI's GPT-3.5 Turbo and built with the [aiogram](https://docs.aiogram.dev/) framework.

---

## ✨ Features

- 💬 Chat with GPT-3.5 Turbo directly from Telegram
- 🧠 Maintains conversation context within a session
- 🧹 Clear conversation history with a simple command
- ⚡ Async, non-blocking architecture via `aiogram`

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [aiogram](https://github.com/aiogram/aiogram) | Telegram Bot framework |
| [OpenAI API](https://platform.openai.com/) | GPT-3.5 Turbo completions |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | Environment variable management |

---

## 📋 Prerequisites

- Python 3.8+
- A [Telegram Bot token](https://core.telegram.org/bots#botfather) (via BotFather)
- An [OpenAI API key](https://platform.openai.com/account/api-keys)

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/heyybot.git
cd heyybot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
TELEGRAM_BOT=your_telegram_bot_token_here
```

### 4. Run the bot

```bash
python main.py
```

---

## 💬 Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Start the bot and see a welcome message |
| `/help`  | Display the help menu with available commands |
| `/clear` | Clear the conversation history and reset context |

Any other message is forwarded to GPT-3.5 Turbo and the response is sent back to you.

---

## 📁 Project Structure

```
heyybot/
├── main.py            # Main bot logic
├── requirements.txt   # Python dependencies
├── .env               # Environment variables (not committed)
└── README.md
```

---

## ⚙️ How It Works

1. User sends a message to the Telegram bot.
2. The message, along with the previous assistant response (for context), is sent to the OpenAI Chat Completions API.
3. The model's reply is stored and sent back to the user in Telegram.
4. Using `/clear` resets the stored context so the next conversation starts fresh.

---

## 🔒 Environment Variables

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | Your OpenAI API key |
| `TELEGRAM_BOT` | Your Telegram bot token from BotFather |

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

---

## 📝 .gitignore Recommendation

```
.env
__pycache__/
*.pyc
```

---

## 🙌 Credits

Created by **Nikhil Vijai**

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).


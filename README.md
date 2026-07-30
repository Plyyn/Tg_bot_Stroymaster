# Telegram Bot for a Construction Company

## About the Project

This project is a Telegram bot developed to automate the initial communication between potential clients and a construction company.

The bot collects contact information and clarifies the client's request before forwarding the structured application to a manager. This reduces response time and simplifies the processing of incoming inquiries.

## Features

- Collects client contact information
- Allows users to choose or describe their inquiry
- Sends completed applications directly to the manager
- Reduces manual processing of requests
- Improves the speed of communication between clients and the company

## Technologies

- Python
- aiogram
- Telegram Bot API

## How It Works

1. The user starts the bot.
2. The bot asks for the client's contact information.
3. The user specifies the topic of their request.
4. The completed application is automatically sent to the manager.
5. The manager contacts the client using the provided information.

## Project Structure

```
├── run.py              # Main bot logic
├── keyboards.py        # Telegram keyboards
├── config.py           # Configuration and bot token
├── requirements.txt    # Project dependencies
└── README.md
```

> *The project structure may differ depending on the implementation.*

## Installation

Clone the repository:

```bash
git clone https://github.com/your_username/your_repository.git
cd your_repository
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your Telegram bot token in `config.py` or via environment variables.

Run the bot:

```bash
python bot.py
```

## Purpose

The project demonstrates practical experience in developing Telegram bots and solving real business tasks through automation. It was created for a construction company to optimize client communication and streamline request processing.

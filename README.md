# telegram-optimize-bot
A Telegram bot that compresses, resizes and converts images, videos and sounds

## Features
- Compress images with three quality levels
- Resize to 25%, 50% or 75%
- Convert between JPG, PNG and WebP
- File validation and automatic temporary file cleanup

## Tech Stack
Python, aiogram 3, Pillow, python-dotenv, pytest

## Setup
1. Clone: git clone https://github.com/YOUR_USERNAME/telegram-image-bot.git(https://github.com/scorpion-emir/telegram-optimize-bot.git)
2. Enter the folder: cd telegram-optimize-bot
3. Create a virtual environment: python -m venv .venv
4. Activate it: .venv\Scripts\activate (Windows) or source .venv/bin/activate (Linux/macOS)
5. Install: pip install -r requirements.txt
6. Copy .env.example to .env and set BOT_TOKEN
7. Run: python -m bot.main

## Tests
pip install -r requirements-dev.txt
python -m pytest

## Limitations
- Maximum input file size: 20 MB
- Images only

## Screenshots
See docs/screenshots.

## License
MIT

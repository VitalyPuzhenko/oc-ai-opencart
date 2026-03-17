from bot.telegram_bot import run_bot
import os
from dotenv import load_dotenv

load_dotenv()

run_bot(os.getenv("BOT_TOKEN"))
import os
from dotenv import load_dotenv

load_dotenv()

print("BOT_TOKEN =", os.getenv("BOT_TOKEN"))
print("DB_HOST =", os.getenv("DB_HOST"))
print("DB_USER =", os.getenv("DB_USER"))
print("DB_NAME =", os.getenv("DB_NAME"))
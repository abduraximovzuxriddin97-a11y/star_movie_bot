import asyncio, logging
from config import bot, dp, main_commands
from Database.models import create_tables
from handler import all_router

from flask import Flask
import threading

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

def run_web():
    app.run(host="0.0.0.0", port=10000)

threading.Thread(target=run_web).start()

async def main():
    for i in all_router:
        dp.include_router(i)

    await main_commands()
    await dp.start_polling(bot)


if __name__ == "__main__":
    create_tables()
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
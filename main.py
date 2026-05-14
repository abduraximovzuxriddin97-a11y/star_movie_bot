import asyncio, logging
from config import bot, dp, main_commands
from Database.models import create_tables
from handler import all_router



async def main():
    for i in all_router:
        dp.include_router(i)

    await main_commands()
    await dp.start_polling(bot)


if __name__ == "__main__":
    create_tables()
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
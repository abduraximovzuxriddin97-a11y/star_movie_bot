import os

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.types import BotCommand, BotCommandScopeDefault

from dotenv import load_dotenv


load_dotenv()


BOT_TOKEN = os.getenv("API_TOKEN")
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()
DB_NAME = "bot.db"


async def main_commands():
    commands=[
        BotCommand(command="start", description="Botni boshlash"),
        BotCommand(command="about", description="Bot haqida bilish"),
        BotCommand(command="help", description="Bot qanday ishlaydi"),
        BotCommand(command="change_lang", description="Bot tilini almashtirish")
    ]
    await bot.set_my_commands(commands=commands, scope=BotCommandScopeDefault())

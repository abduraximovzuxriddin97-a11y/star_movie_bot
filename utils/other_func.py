import json

from config import bot
from Database.channels_db import get_id_channels


async def check_channels_func(tg_id):
    channels_id = get_id_channels()

    for i in channels_id:
        subcribed = await bot.get_chat_member(i[0], tg_id)

        if subcribed.status not in ['creator', 'administrator', 'member']:
            return "NO SUBCRIBE"

    return True

def  translate_lang(text, lang):
    with open("translate.json", "r", encoding="utf-8") as file:
        data = json.load(file)

        return data[text][lang]

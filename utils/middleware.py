from aiogram.filters import BaseFilter
from aiogram.types import Message
from aiogram import Bot

from Database.channels_db import get_channels

class IsSubscribedFilter(BaseFilter):
    async def __call__(self, message: Message, bot: Bot) -> bool:
        user_id = message.from_user.id
        channels = get_channels()

        for channel_id, url in channels:
            try:
                member = await bot.get_chat_member(chat_id=channel_id, user_id=user_id)

                if member.status in ["left", "kicked"]:
                    return False

            except Exception as e:
                return False

        return True
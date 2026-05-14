from aiogram import Router, F
from aiogram.types import Message
from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button
from Database.users_db import get_user_lang


about_com_router = Router()


@about_com_router.message(F.text == "/about")
async def about_com_cmd(msg: Message):
    result = await check_channels_func(msg.from_user.id)
    if not result == True:
        return await msg.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    user_lang = get_user_lang(msg.from_user.id)
    user_name = msg.from_user.full_name
    await msg.answer(translate_lang("__ABOUT_COMMAND__", user_lang).replace("{name}", user_name))

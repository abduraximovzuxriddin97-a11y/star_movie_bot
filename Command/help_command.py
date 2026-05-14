from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from utils.other_func import translate_lang, check_channels_func
from Database.users_db import get_user_lang
from Main_buttons.inline import channels_button


help_command_router = Router()


@help_command_router.message(F.text == "/help")
async def help_com_cmd(msg: Message):
    result = await check_channels_func(msg.from_user.id)
    if not result == True:
        return await msg.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    user_lang = get_user_lang(msg.from_user.id)
    await msg.answer(translate_lang("__HELP_COMMAND__", user_lang))
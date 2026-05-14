from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from Database.users_db import get_user_lang, update_user_lang
from utils.other_func import translate_lang
from Main_buttons.inline import change_lang_button, channels_button
from utils.other_func import check_channels_func


change_lang_router = Router()


@change_lang_router.message(F.text == "/change_lang")
async def change_lang_cmd(msg: Message):
    result = await check_channels_func(msg.from_user.id)
    if not result == True:
        return await msg.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    user_lang = get_user_lang(msg.from_user.id)
    await msg.answer(translate_lang("__CHOOSE_LANG__", user_lang), reply_markup=change_lang_button)


@change_lang_router.callback_query(F.data.startswith("change_lang:"))
async def choosed_lang_cmd(call: CallbackQuery):
    new_user_lang = call.data.split(":")[1]
    user_id = call.from_user.id

    update_user_lang(
        new_user_lang,
        user_id
    )

    await call.answer(translate_lang("__UPDATE_LANG__", new_user_lang), show_alert=False)
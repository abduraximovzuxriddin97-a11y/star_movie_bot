from aiogram import Router, F
from aiogram.types import CallbackQuery
from Main_buttons.inline import all_channels_button, channels_button
from Database.users_db import get_user_lang
from utils.other_func import translate_lang, check_channels_func


see_channels_router = Router()


@see_channels_router.callback_query(F.data == "see_channels_menu")
async def see_all_channels_cmd(call: CallbackQuery):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    await call.message.delete()
    user_lang = get_user_lang(call.from_user.id)
    button_text = translate_lang("__ADD_CHANNEL_BUTTON__", user_lang)
    await call.message.answer(translate_lang("__SEE_ALL_CHANNELS__", user_lang), reply_markup=all_channels_button(button_text))
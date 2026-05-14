from aiogram import Router, F
from aiogram.types import CallbackQuery
from Database.users_db import get_user_lang
from Main_buttons.inline import see_admins_buttons, channels_button
from utils.other_func import translate_lang, check_channels_func


see_admins_router = Router()


@see_admins_router.callback_query(F.data == "see_admins_menu")
async def see_admins_cmd(call: CallbackQuery):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    await call.message.delete()

    user_lang = get_user_lang(call.from_user.id)
    admins_text = translate_lang("__ADMINS_TEXT__", user_lang)
    admins_button_text = translate_lang("__ADMINS_MENU_BUTTON__", user_lang)
    await call.message.answer(admins_text, reply_markup=see_admins_buttons(admins_button_text))
    

@see_admins_router.callback_query(F.data == "admin_to_admins")
async def back_admins_cmd(call: CallbackQuery):
    await call.message.delete()

    user_lang = get_user_lang(call.from_user.id)
    admins_text = translate_lang("__ADMINS_TEXT__", user_lang)
    admins_button_text = translate_lang("__ADMINS_MENU_BUTTON__", user_lang)
    await call.message.answer(admins_text, reply_markup=see_admins_buttons(admins_button_text))

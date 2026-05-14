from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button
from Database.users_db import get_user_lang
from Database.admin_db import see_all_users


see_users_number_router = Router()


@see_users_number_router.callback_query(F.data == "see_users_of_number")
async def see_users_of_number(call: CallbackQuery):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    all_users_number = see_all_users()

    user_lang = get_user_lang(call.from_user.id)
    text = translate_lang("__SEE_ALL_USERS_TEXT__", f"{user_lang}")
    update_text = text.replace("{all_users}", f"{all_users_number}")

    await call.answer(update_text, show_alert=True)

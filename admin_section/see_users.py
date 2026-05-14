from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.other_func import translate_lang, check_channels_func
from Main_buttons.inline import channels_button, see_all_users_button
from Database.users_db import get_user_lang
from Database.admin_db import see_all_users


see_users_router = Router()


@see_users_router.callback_query(F.data == "see_users_menu")
async def see_users_cmd(call: CallbackQuery):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    await call.message.delete()

    user_lang = get_user_lang(call.from_user.id)

    update_text = translate_lang("__ALL_USERS_TEXT__", user_lang)

    see_users_number = translate_lang("__SEE_USERS_NUMBER__", user_lang)
    send_msg_users = translate_lang("__SEND_MSG_USERS__", user_lang)

    await call.message.answer(update_text, reply_markup=see_all_users_button(see_users_number, send_msg_users))

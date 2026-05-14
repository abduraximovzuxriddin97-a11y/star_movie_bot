from aiogram import Router, F
from aiogram.types import CallbackQuery
from Database.admin_db import make_admin_user
from utils.other_func import translate_lang
from Database.users_db import get_user_lang
from utils.other_func import check_channels_func
from Main_buttons.inline import channels_button


delete_admin_router = Router()


@delete_admin_router.callback_query(F.data.startswith("delete_admin:"))
async def delete_admin_cmd(call: CallbackQuery):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    user_tg_id = call.data.split(":")[1]

    make_admin_user(
        user_tg_id
    )
    user_lang = get_user_lang(call.from_user.id)
    await call.answer(translate_lang("__DELETE_ADMIN__", user_lang), show_alert=True)
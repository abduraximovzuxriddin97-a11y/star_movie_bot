from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button, admin_info_button
from Database.admin_db import get_admin_info


admin_info_router = Router()


@admin_info_router.callback_query(F.data.startswith("some_admin:"))
async def saw_admin_info_cmd(call: CallbackQuery):
    user_tg_id = call.data.split(":")[1]
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    admin_info = get_admin_info(user_tg_id)
    id, tg_id, name, username, lang, is_admin, time = admin_info

    text = translate_lang("__ADMIN_INFO_TEXT__", lang)

    updated_text = (
        text.replace("{full_name}", f"<b>{name}</b>")
            .replace("{admin_username}", f"<i>{username}</i>")
            .replace("{tg_id}", f"<code>{tg_id}</code>")
    )

    button_text = translate_lang("__ADMIN_INFO_BUTTON_TEXT", lang)
    await call.message.delete()
    await call.message.answer(updated_text, reply_markup=admin_info_button(tg_id, button_text))
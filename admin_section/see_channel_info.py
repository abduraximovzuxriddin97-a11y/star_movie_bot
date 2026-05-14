from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button, channel_info_button, all_channels_button
from Database.users_db import get_user_lang
from Database.channels_db import get_channel


see_channel_router = Router()


@see_channel_router.callback_query(F.data.startswith("channel:"))
async def see_channel_info_cmd(call: CallbackQuery):
    await call.message.delete()
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())
    user_lang = get_user_lang(call.from_user.id)
    data = call.data.split(":")[1]

    channel_info = get_channel(data)
    id, name, url, channel_id, time = channel_info

    text = translate_lang("__SEE_CHANNEL_INFO__", user_lang)
    update_text = (
        text.replace("{channel_name}", f"{name}")
            .replace("{channel_URL}", f"{url}")
            .replace("{channel_ID}", f"<code>{channel_id}</code>")
    )

    button_text = translate_lang("__DELETE_BUTTON_TEXT__", user_lang)
    await call.message.answer(update_text, reply_markup=channel_info_button(channel_id, button_text))


@see_channel_router.callback_query(F.data == "channel_to_channels")
async def back_channels(call: CallbackQuery):
    await call.message.delete()
    user_lang = get_user_lang(call.from_user.id)
    button_text = translate_lang("__ADD_CHANNEL_BUTTON__", user_lang)
    await call.message.answer(translate_lang("__SEE_ALL_CHANNELS__", user_lang), reply_markup=all_channels_button(button_text))
from aiogram import Router, F
from aiogram.types import CallbackQuery
from Database.channels_db import delete_channel
from utils.other_func import translate_lang, check_channels_func
from Database.users_db import get_user_lang
from Main_buttons.inline import channels_button


delete_channel_router = Router()


@delete_channel_router.callback_query(F.data.startswith("delete_channel:"))
async def delete_channel_cmd(call: CallbackQuery):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    channel_id = call.data.split(":")[1]

    delete_channel(
        channel_id
    )

    user_lang = get_user_lang(call.from_user.id)
    await call.answer(translate_lang("__DELETED_CHANNEL", user_lang), show_alert=True)
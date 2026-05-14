from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from States.add_channel_state import AddChannel
from Database.users_db import get_user_lang
from Database.channels_db import add_channel, get_channel
from utils.other_func import translate_lang, check_channels_func
from Main_buttons.inline import channels_button, all_channels_button
from config import bot


add_channel_router = Router()


@add_channel_router.callback_query(F.data == "add_channel")
async def add_channel_cmd(call: CallbackQuery, state: FSMContext):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    user_lang = get_user_lang(call.from_user.id)
    await call.message.answer(translate_lang("__INPUT_CHANNEL_NAME__", user_lang))
    await state.set_state(AddChannel.channel_name)


@add_channel_router.message(AddChannel.channel_name)
async def get_channel_name(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(channel_name=msg.text)
    await msg.answer(translate_lang("__INPUT_CHANNEL_URL__", user_lang))
    await state.set_state(AddChannel.channel_url)


@add_channel_router.message(AddChannel.channel_url)
async def get_channel_url(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    if not msg.text.startswith("https://t.me/"):
        return await msg.answer(translate_lang("__ERROR_CHANNEL_URL__", user_lang))
    
    await state.update_data(channel_url=msg.text)

    data = await state.get_data()

    channel_name = data['channel_name']
    channel_url = data['channel_url']

    try:
        channel_username = channel_url.split("/")[-1]
        chat = await bot.get_chat(f"@{channel_username}")
        channel_id = chat.id
    except Exception as error:
        return await msg.answer(f"Kechirasiz xatolik:\n{error}")


    if get_channel(channel_id):
        user_lang = get_user_lang(msg.from_user.id)
        button_text = translate_lang("__ADD_CHANNEL_BUTTON__", user_lang)
        await msg.answer(translate_lang("__CHANNEL_IS_AVAILABLE", user_lang), reply_markup=all_channels_button(button_text))
        await state.clear()
        return


    add_channel(
        channel_name,
        channel_url,
        channel_id
    )

    await msg.answer(translate_lang("__ADDED_CHANNEL__", user_lang))
    await state.clear()

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from config import bot
from Database.users_db import check_user, add_user, get_user_lang
from Main_buttons.inline import channels_button, user_lang_button, start_button
from utils.other_func import check_channels_func, translate_lang


start_com_router = Router()


@start_com_router.message(F.text == "/start")
async def start_com_cmd(msg: Message):
    result = await check_channels_func(msg.from_user.id)
    if not result == True:
        return await msg.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())
    else:
        if check_user(msg.from_user.id):
            user_lang = get_user_lang(msg.from_user.id)
            search_movie_by_code = translate_lang("__SEARCH_MOVIE_BYCODE__", user_lang)
            random_text = translate_lang("__SEARCH_MOVIE_RANDOM__", user_lang)
            return msg.answer(translate_lang("__START_GREETING__", user_lang), reply_markup=start_button(search_movie_by_code, random_text))
        
        await msg.answer("Til tanlang", reply_markup=user_lang_button)
    

@start_com_router.callback_query(F.data == "check_this_channel")
async def checked_channel_cmd(call: CallbackQuery):
    unsubcribe = []

    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.answer("❌Siz hamma kanallarga obuna bo'lmagansiz", show_alert=False)

    if check_user(call.from_user.id):
        user_lang = get_user_lang(call.from_user.id)
        await call.answer("✅Raxmat sizga kanallarga obuna bo'ldingiz", show_alert=False)
        search_movie_by_code = translate_lang("__SEARCH_MOVIE_BYCODE__", user_lang)
        random_text = translate_lang("__SEARCH_MOVIE_RANDOM__", user_lang)
        return call.message.answer(translate_lang("__START_GREETING__", user_lang), reply_markup=start_button(search_movie_by_code, random_text))
        
    await call.message.delete()
    await call.answer("✅Raxmat sizga kanallarga obuna bo'ldingiz", show_alert=False)
    await call.message.answer("Til tanlang", reply_markup=user_lang_button)


@start_com_router.callback_query(F.data.startswith("lang:"))
async def choose_lang(call: CallbackQuery):
    user_lang = call.data.split(":")[1]

    if check_user(call.from_user.id):
        search_movie_by_code = translate_lang("__SEARCH_MOVIE_BYCODE__", user_lang)
        random_text = translate_lang("__SEARCH_MOVIE_RANDOM__", user_lang)
        return call.message.answer(translate_lang("__START_GREETING__", user_lang), reply_markup=start_button(search_movie_by_code, random_text))

    add_user(
        call.from_user.id,
        call.from_user.full_name, 
        call.from_user.username,
        user_lang
    )

    user_lang = get_user_lang(call.from_user.id)
    search_movie_by_code = translate_lang("__SEARCH_MOVIE_BYCODE__", user_lang)
    random_text = translate_lang("__SEARCH_MOVIE_RANDOM__", user_lang)
    call.message.answer(translate_lang("__START_GREETING__", user_lang), reply_markup=start_button(search_movie_by_code, random_text))

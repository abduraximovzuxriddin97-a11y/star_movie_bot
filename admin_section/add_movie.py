from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button, movies_button, go_to_bot
from Database.users_db import get_user_lang
from Database.movies_db import add_movie
from States.add_movie_state import AddMovie
from config import bot


add_movie_router = Router()


@add_movie_router.callback_query(F.data == "add_movie")
async def add_movie_cmd(call: CallbackQuery, state: FSMContext):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())
    
    user_lang = get_user_lang(call.from_user.id)
    await call.message.answer(translate_lang("__GET_MOVIE_NAME__", user_lang))
    await state.set_state(AddMovie.name)


@add_movie_router.message(AddMovie.name)
async def get_name_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(name=msg.text)
    await msg.answer(translate_lang("__GET_MOVIE_DESCRIPTION__", user_lang))
    await state.set_state(AddMovie.description)


@add_movie_router.message(AddMovie.description)
async def get_description_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(description=msg.text)
    await msg.answer(translate_lang("__GET_MOVIE_COUNTRY__", user_lang))
    await state.set_state(AddMovie.country)


@add_movie_router.message(AddMovie.country)
async def get_country_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(country=msg.text)
    await msg.answer(translate_lang("__GET_MOVIE_LANG__", user_lang))
    await state.set_state(AddMovie.movie_lang)


@add_movie_router.message(AddMovie.movie_lang)
async def get_movie_lang_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(movie_lang=msg.text)
    await msg.answer(translate_lang("__GET_MOVIE_YEAR__", user_lang))
    await state.set_state(AddMovie.year)


@add_movie_router.message(AddMovie.year)
async def get_year_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(year=msg.text)
    await msg.answer(translate_lang("__GET_MOVIE_CODE__", user_lang))
    await state.set_state(AddMovie.movie_code)


@add_movie_router.message(AddMovie.movie_code)
async def get_movie_code_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(movie_code=msg.text)
    await msg.answer(translate_lang("__GET_MOVIE_IMAGE__", user_lang))
    await state.set_state(AddMovie.poster_image)


@add_movie_router.message(AddMovie.poster_image)
async def get_poster_image(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    if not msg.photo:
        return await msg.answer(translate_lang("__PLEASE_SEND_PHOTO__", user_lang))
    
    await state.update_data(poster_image=msg.photo[-1].file_id)
    await msg.answer(translate_lang("__GET_MOVIE__", user_lang))
    await state.set_state(AddMovie.video_id)


@add_movie_router.message(AddMovie.video_id)
async def get_video_id(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    if not msg.video:
        return await msg.answer(translate_lang("__PLEASE_SEND_VIDEO__", user_lang))
    
    await state.update_data(video_id=msg.video.file_id)
    data = await state.get_data()

    add_movie(
        data['name'],
        data['description'],
        data['country'],
        data['movie_lang'],
        data['year'],
        data['movie_code'],
        data['poster_image'],
        data['video_id']
    )

    new_movie_info_message = f"""
{data['name']}
Janri: {data['description']}
Davlati: {data['country']}
Tili: {data['movie_lang']}
KODI: <code>{data['movie_code']}</code>
"""

    button_text = translate_lang("__ADD_MOVIES_BUTTON_TEXT__", user_lang)
    see_movie_button_text = translate_lang("__SEE_MOVIE_BUTTON_TEXT__", user_lang)
    await msg.answer(translate_lang("__ADDED_MOVIE__", user_lang), reply_markup=movies_button(button_text, see_movie_button_text))


    try:
        await bot.send_photo(-1003800625039, data['poster_image'], caption=new_movie_info_message, reply_markup=go_to_bot())
    except Exception as e:
        await msg.answer(f"Yangi film haqida kanalga xabar yuborishda xatolik bo'ldi:\n {e}")

    await state.clear()

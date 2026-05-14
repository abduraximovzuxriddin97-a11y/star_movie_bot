from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from utils.other_func import translate_lang, check_channels_func
from Main_buttons.inline import channels_button, start_button, download_movie
from Database.users_db import get_user_lang
from Database.movies_db import get_movie_bycode
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext


class MovieCodeEnter(StatesGroup):
    movie_code = State()


search_movie_router = Router()


@search_movie_router.callback_query(F.data == "search_movie")
async def search_movie_cmd(call: CallbackQuery, state: FSMContext):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())
    
    user_lang = get_user_lang(call.from_user.id)

    await call.message.answer(translate_lang("__ENTER_MOVIE_CODE__", user_lang))
    await state.set_state(MovieCodeEnter.movie_code)


@search_movie_router.message(MovieCodeEnter.movie_code)
async def geted_movie_code(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    movie_code = msg.text

    if not get_movie_bycode(movie_code):
        await state.clear()
        search_movie_by_code = translate_lang("__SEARCH_MOVIE_BYCODE__", user_lang)
        random_text = translate_lang("__SEARCH_MOVIE_RANDOM__", user_lang)
        return await msg.answer(translate_lang("__NO_MOVIE__", user_lang), reply_markup=start_button(search_movie_by_code, random_text))
    
    movie_info = get_movie_bycode(movie_code)
    id, title, description, country, lang, year, code, poster_img, video_id, time = movie_info

    movie_info_text = translate_lang("__FOUND_MOVIE__", user_lang)
    update_text = (
        movie_info_text.replace("{name}", f"{title}")
                       .replace("{janr}", f"{description}")
                       .replace("{country}", f"{country}")
                       .replace("{language}", f"{lang}")
    )
    download_text = translate_lang("__START_DOWNLOAD__", user_lang)
    await msg.answer_photo(poster_img, caption=update_text, reply_markup=download_movie(download_text, code))
    await state.clear()


@search_movie_router.callback_query(F.data.startswith("start_download:"))
async def start_download_cmd(call: CallbackQuery):
    await call.message.delete()
    user_lang = get_user_lang(call.from_user.id)

    movie_code = call.data.split(":")[1]
    movie_info = get_movie_bycode(movie_code)
    id, title, description, country, lang, year, code, poster_img, video_id, time = movie_info

    movie_info_text = translate_lang("__DOWNLOADED_MOVIE__", user_lang)
    update_text = (
        movie_info_text.replace("{bot_username}", f"constellation_movies_bot")
    )
    await call.message.answer_video(video_id, caption=update_text)

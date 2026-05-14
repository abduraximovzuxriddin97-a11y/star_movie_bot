from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button, movie_info_back, movies_button
from aiogram.fsm.state import State, StatesGroup
from Database.movies_db import get_movie_bycode, get_all_film, number_of_movies
from Database.users_db import get_user_lang


class SeeMovieInfo(StatesGroup):
    code = State()


see_movie_info_router = Router()


@see_movie_info_router.callback_query(F.data == "see_movie")
async def see_movie_cmd(call: CallbackQuery, state: FSMContext):
    await call.message.delete()

    user_lang = get_user_lang(call.from_user.id)

    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())
    
    await call.message.answer(translate_lang("__GET_MOVIE_BYCODE__", user_lang))
    await state.set_state(SeeMovieInfo.code)


@see_movie_info_router.message(SeeMovieInfo.code)
async def get_movie_code(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)

    movie_code = msg.text

    if not get_movie_bycode(movie_code):
        button_text = translate_lang("__ADD_MOVIES_BUTTON_TEXT__", user_lang)
        see_movie_button_text = translate_lang("__SEE_MOVIE_BUTTON_TEXT__", user_lang)
        return await msg.answer(translate_lang("__NO_MOVIE__", user_lang), reply_markup=movies_button(button_text, see_movie_button_text))

    movie_info = get_movie_bycode(movie_code)

    id, title, description, country, movie_lang, year, code, poster_img, video_id, time = movie_info

    movie_info_text = translate_lang("__MOVIE_INFO_TEXT__", user_lang)
    update_text = (
        movie_info_text.replace("{movie_name}", f"{title}")
                       .replace("{movie_genre}", f"{description}")
                       .replace("{movie_country}", f"{country}")
                       .replace("{movie_lang}", f"{movie_lang}")
                       .replace("{movie_year}", f"{year}")
    )

    await msg.answer_photo(poster_img, caption=update_text, reply_markup=movie_info_back(translate_lang("__DELETE_MOVIE__", user_lang), code))


@see_movie_info_router.callback_query(F.data == "movie_to_movies_menu")
async def back_movies_cmd(call: CallbackQuery):
    await call.message.delete()

    user_lang = get_user_lang(call.from_user.id)
    
    if not get_all_film():
        button_text = translate_lang("__ADD_MOVIES_BUTTON_TEXT__", user_lang)
        see_movie_button_text = translate_lang("__SEE_MOVIE_BUTTON_TEXT__", user_lang)
        return await call.message.answer(translate_lang("__NO_MOVIES__", user_lang), reply_markup=movies_button(button_text, see_movie_button_text))
    

    all_movies = number_of_movies()
    text = translate_lang("__SEE_ALL_MOVIES__", user_lang)
    update_text = (
        text.replace("{number_of_movies}", f"{all_movies}")
    )
    
    button_text = translate_lang("__ADD_MOVIES_BUTTON_TEXT__", user_lang)
    see_movie_button_text = translate_lang("__SEE_MOVIE_BUTTON_TEXT__", user_lang)
    await call.message.answer(update_text, reply_markup=movies_button(button_text, see_movie_button_text))

from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button, movies_button
from Database.users_db import get_user_lang
from Database.movies_db import get_all_film, number_of_movies


see_films_router = Router()


@see_films_router.callback_query(F.data == "see_films_menu")
async def see_all_films_cmd(call: CallbackQuery):
    await call.message.delete()
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())
    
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

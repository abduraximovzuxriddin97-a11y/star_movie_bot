from aiogram import Router, F
from aiogram.types import CallbackQuery
from utils.other_func import translate_lang, check_channels_func
from Database.users_db import get_user_lang
from Database.movies_db import get_movie_bycode, delete_movie, number_of_movies
from Main_buttons.inline import channels_button, yes_or_no_button, movies_button
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


class DeleteMovie(StatesGroup):
    movie_code = State()


delete_movie_router = Router()


@delete_movie_router.callback_query(F.data.startswith("delete_movie:"))
async def delete_movie_cmd(call: CallbackQuery, state: FSMContext):
    await call.message.delete()
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    user_lang = get_user_lang(call.from_user.id)
    movie_code = call.data.split(":")[1]
    await state.update_data(movie_code=movie_code)

    movie_info = get_movie_bycode(movie_code)

    text_yes = translate_lang("__CHOOSED_YES__", user_lang)
    text_no = translate_lang("__CHOOSED_NO__", user_lang)
    message_text = translate_lang("__YES_NO_DELETE__", user_lang)
    update_text = (
        message_text.replace("{movie_name}", f"{movie_info[1]}")
    )
    await call.message.answer_photo(movie_info[7], caption=update_text, reply_markup=yes_or_no_button(text_yes, text_no))


@delete_movie_router.callback_query(F.data.startswith("yes_or_no_choose:"))
async def get_yes_or_no_cmd(call: CallbackQuery, state: FSMContext):
    movie_code = await state.get_data()
    data = call.data.split(":")[1]

    user_lang = get_user_lang(call.from_user.id)

    text_yes = translate_lang("__CHOOSED_YES__", user_lang)
    text_no = translate_lang("__CHOOSED_NO__", user_lang)

    if data == text_yes:
        delete_movie(
            movie_code['movie_code']
        )

        await state.clear()
        await call.message.answer(translate_lang("__DELETED_MOVIE__", user_lang))
        all_movies = number_of_movies()
        text = translate_lang("__SEE_ALL_MOVIES__", user_lang)
        update_text = (
            text.replace("{number_of_movies}", f"{all_movies}")
        )
        
        button_text = translate_lang("__ADD_MOVIES_BUTTON_TEXT__", user_lang)
        see_movie_button_text = translate_lang("__SEE_MOVIE_BUTTON_TEXT__", user_lang)
        return await call.message.answer(update_text, reply_markup=movies_button(button_text, see_movie_button_text))
    
    if data == text_no:
        await call.message.delete()
        await state.clear()
        await call.message.answer(translate_lang("__NO_DELETED_MOVIE__", user_lang))
        all_movies = number_of_movies()
        text = translate_lang("__SEE_ALL_MOVIES__", user_lang)
        update_text = (
            text.replace("{number_of_movies}", f"{all_movies}")
        )
        
        button_text = translate_lang("__ADD_MOVIES_BUTTON_TEXT__", user_lang)
        see_movie_button_text = translate_lang("__SEE_MOVIE_BUTTON_TEXT__", user_lang)
        return await call.message.answer(update_text, reply_markup=movies_button(button_text, see_movie_button_text))

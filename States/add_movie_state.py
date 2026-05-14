from aiogram.fsm.state import State, StatesGroup

class AddMovie(StatesGroup):
    name = State()
    description = State()
    country = State()
    movie_lang = State()
    year = State()
    movie_code = State()
    poster_image = State()
    video_id = State()

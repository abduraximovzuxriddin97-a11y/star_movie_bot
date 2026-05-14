from aiogram.fsm.state import State, StatesGroup

class AddChannel(StatesGroup):
    channel_name = State()
    channel_url = State()
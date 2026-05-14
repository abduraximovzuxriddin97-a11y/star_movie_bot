from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from utils.other_func import check_channels_func, translate_lang
from Main_buttons.inline import channels_button, see_all_users_button
from Database.users_db import get_user_lang, get_users_id


class SendMessageUsers(StatesGroup):
    letter = State()


send_msg_router = Router()


@send_msg_router.callback_query(F.data == "send_msg_users")
async def send_msg_users_cmd(call: CallbackQuery, state: FSMContext):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    user_lang = get_user_lang(call.from_user.id)
    await call.message.answer(translate_lang("__START_SEND_MESSAGE__", user_lang))
    await state.set_state(SendMessageUsers.letter)


@send_msg_router.message(SendMessageUsers.letter)
async def geted_letter_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    users_id = get_users_id()
    for i in users_id:
        if i[0] == msg.from_user.id:
            continue

        await msg.send_copy(chat_id=i[0])
    
    user_lang = get_user_lang(msg.from_user.id)

    update_text = translate_lang("__ALL_USERS_TEXT__", user_lang)

    see_users_number = translate_lang("__SEE_USERS_NUMBER__", user_lang)
    send_msg_users = translate_lang("__SEND_MSG_USERS__", user_lang)

    await msg.answer(translate_lang("__SENDED_MESSAGE__", user_lang), reply_markup=see_all_users_button(see_users_number, send_msg_users))
    await state.clear()

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from Database.admin_db import make_user_admin
from Database.users_db import get_user_lang
from utils.other_func import translate_lang, check_channels_func
from Main_buttons.inline import see_admins_buttons, channels_button
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

class AddAdminState(StatesGroup):
    tg_id_state = State()

add_admin_router = Router()


@add_admin_router.callback_query(F.data == "add_admin")
async def add_admin_cmd(call: CallbackQuery, state: FSMContext):
    result = await check_channels_func(call.from_user.id)
    if not result == True:
        return await call.message.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())
    
    await call.message.delete()
    user_lang = get_user_lang(call.from_user.id)
    await call.message.answer(translate_lang("__ADD_ADMIN__", user_lang))
    await state.set_state(AddAdminState.tg_id_state)


@add_admin_router.message(AddAdminState.tg_id_state)
async def addded_admin_cmd(msg: Message, state: FSMContext):
    user_lang = get_user_lang(msg.from_user.id)
    await state.update_data(tg_id_state=msg.text)
    data = await state.get_data()

    user = make_user_admin(data['tg_id_state'])

    if user == "NO USER":
        await msg.answer(translate_lang("__NO_USER__", user_lang))
    
        user_lang = get_user_lang(msg.from_user.id)
        admins_text = translate_lang("__ADMINS_TEXT__", user_lang)
        admins_button_text = translate_lang("__ADMINS_MENU_BUTTON__", user_lang)
        return await msg.answer(admins_text, reply_markup=see_admins_buttons(admins_button_text))
    
    elif user == "HE IS ADMIN":
        await msg.answer(translate_lang("__HE_IS_ADMIN__", user_lang))

        user_lang = get_user_lang(msg.from_user.id)
        admins_text = translate_lang("__ADMINS_TEXT__", user_lang)
        admins_button_text = translate_lang("__ADMINS_MENU_BUTTON__", user_lang)
        return await msg.answer(admins_text, reply_markup=see_admins_buttons(admins_button_text))
    
    else:
        await msg.answer(translate_lang("__MAKED_USER_ADMIN__", user_lang))
    
        user_lang = get_user_lang(msg.from_user.id)
        admins_text = translate_lang("__ADMINS_TEXT__", user_lang)
        admins_button_text = translate_lang("__ADMINS_MENU_BUTTON__", user_lang)
        await msg.answer(admins_text, reply_markup=see_admins_buttons(admins_button_text))
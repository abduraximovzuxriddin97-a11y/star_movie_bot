from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from Database.admin_db import check_admin
from Main_buttons.inline import admin_menu_button
from Database.users_db import get_user_lang
from utils.other_func import translate_lang, check_channels_func
from Main_buttons.inline import channels_button


admin_router = Router()


@admin_router.message(F.text == "/admin")
async def admins_section_cmd(msg: Message):
    result = await check_channels_func(msg.from_user.id)
    if not result == True:
        return await msg.answer("Siz kanallarga obuna bo'lmagansiz\nIltimos obuna bo'ling", reply_markup=channels_button())

    if check_admin(msg.from_user.id) == False:
        return

    user_lang = get_user_lang(msg.from_user.id)

    btns = translate_lang("__ADMIN_MENU_BUTTONS__", user_lang)

    new_btns = btns.split(", ")

    admins = new_btns[0]
    users = new_btns[1]
    films = new_btns[2]
    channels = new_btns[3]

    await msg.answer(translate_lang("__ADMIN_MENU__", user_lang), reply_markup=admin_menu_button(admins, users, films, channels))


@admin_router.callback_query(F.data == "menu_to_admin_menu")
async def back_admin_menu_cmd(call: CallbackQuery):
    await call.message.delete()
    
    user_lang = get_user_lang(call.from_user.id)

    btns = translate_lang("__ADMIN_MENU_BUTTONS__", user_lang)

    new_btns = btns.split(", ")

    admins = new_btns[0]
    users = new_btns[1]
    films = new_btns[2]
    channels = new_btns[3]

    await call.message.answer(translate_lang("__ADMIN_MENU__", user_lang), reply_markup=admin_menu_button(admins, users, films, channels))
    
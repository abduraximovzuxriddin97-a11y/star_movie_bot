from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from Database.channels_db import get_url_channels, get_all_channel
from Database.admin_db import get_admins


def channels_button():
    button = InlineKeyboardBuilder()

    channels_url = get_url_channels()
    a = 0
    for i in channels_url:
        a += 1
        button.button(
            text=f"{a}-kanal", url=f"{i[0]}", callback_data=f"url{i[0]}"
        )
    
    button.button(
        text="✅Tekshish", callback_data="check_this_channel"
    )

    button.adjust(1)
    return button.as_markup()


user_lang_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿Uzbek", callback_data="lang:uz")           
        ],
        [
            InlineKeyboardButton(text="🏴󠁧󠁢󠁥󠁮󠁧󠁿English", callback_data="lang:en")           
        ],
        [
            InlineKeyboardButton(text="🇷🇺Russian", callback_data="lang:ru")           
        ]
    ]
)


change_lang_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿Uzbek", callback_data="change_lang:uz")           
        ],
        [
            InlineKeyboardButton(text="🏴󠁧󠁢󠁥󠁮󠁧󠁿English", callback_data="change_lang:en")           
        ],
        [
            InlineKeyboardButton(text="🇷🇺Russian", callback_data="change_lang:ru")           
        ]
    ]
)


def admin_menu_button(admins, users, films, channels):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=admins, callback_data="see_admins_menu"
    )

    keyboard.button(
        text=users, callback_data="see_users_menu"
    )

    keyboard.button(
        text=films, callback_data="see_films_menu"
    )

    keyboard.button(
        text=channels, callback_data="see_channels_menu"
    )

    keyboard.adjust(1)
    return keyboard.as_markup()


def see_admins_buttons(add_admin_text):
    keyboard = InlineKeyboardBuilder()

    all_admins = get_admins()

    for i in all_admins:
        id, tg_id, name, username, language, is_admin, time = i

        keyboard.button(
            text=name, callback_data=f"some_admin:{tg_id}"
        )
    
    keyboard.button(
        text=add_admin_text, callback_data="add_admin"
    )

    keyboard.button(
        text="⬅️back", callback_data="menu_to_admin_menu"
    )

    keyboard.adjust(1)
    return keyboard.as_markup()


def admin_info_button(tg_id, button_text):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=button_text, callback_data=f"delete_admin:{tg_id}"
    )

    keyboard.button(
        text="⬅️back", callback_data="admin_to_admins"
    )

    keyboard.adjust(1)
    return keyboard.as_markup()


def see_all_users_button(see_users, send_msg):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=see_users, callback_data="see_users_of_number"
    )

    keyboard.button(
        text=send_msg, callback_data="send_msg_users"
    )

    keyboard.button(
        text="⬅️back", callback_data="menu_to_admin_menu"
    )

    keyboard.adjust(2)
    return keyboard.as_markup()



def all_channels_button(button_text):
    keyboard = InlineKeyboardBuilder()

    channels = get_all_channel()

    for i in channels:
        id, name, url, channel_id, time = i

        keyboard.button(
            text=name, callback_data=f"channel:{channel_id}"
        )
    
    keyboard.button(
        text=button_text, callback_data="add_channel"
    )

    keyboard.button(
        text="⬅️back", callback_data="menu_to_admin_menu"
    )

    keyboard.adjust(1)
    return keyboard.as_markup()


def channel_info_button(channel_id, button_text):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=button_text, callback_data=f"delete_channel:{channel_id}"
    )

    keyboard.button(
        text="⬅️back", callback_data="channel_to_channels"
    )

    keyboard.adjust(2)
    return keyboard.as_markup()


def movies_button(button_text, see_movie_text):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=button_text, callback_data="add_movie"
    )

    keyboard.button(
        text=see_movie_text, callback_data="see_movie"
    )

    keyboard.button(
        text="⬅️back", callback_data="menu_to_admin_menu"
    )

    keyboard.adjust(2)
    return keyboard.as_markup()


def movie_info_back(button_text, movie_code):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=button_text, callback_data=f"delete_movie:{movie_code}"
    )

    keyboard.button(
        text="⬅️back", callback_data="movie_to_movies_menu"
    )

    keyboard.adjust(2)
    return keyboard.as_markup()


def yes_or_no_button(yes, no):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=yes, callback_data=f"yes_or_no_choose:{yes}"
    )

    keyboard.button(
        text=no, callback_data=f"yes_or_no_choose:{no}"
    )

    keyboard.adjust(2)
    return keyboard.as_markup()


def start_button(search_movie_by_code, random_text):
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text=search_movie_by_code, callback_data="search_movie"
    )

    keyboard.button(
        text=random_text, callback_data="search_random_movie"
    )

    keyboard.adjust(2)
    return keyboard.as_markup()


def download_movie(download_text, code):
    keyboard = InlineKeyboardBuilder()


    keyboard.button(
        text=download_text, callback_data=f"start_download:{code}"
    )

    keyboard.button(
        text="❌", callback_data="no_need"
    )

    keyboard.adjust(2)
    return keyboard.as_markup()


def go_to_bot():
    keyboard = InlineKeyboardBuilder()

    keyboard.button(
        text="Botga o'tish", url="https://t.me/constellation_movies_bot"
    )

    keyboard.adjust(1)
    return keyboard.as_markup()

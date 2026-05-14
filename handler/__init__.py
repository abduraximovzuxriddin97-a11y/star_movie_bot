from Command.start_command import start_com_router
from Command.change_lang_command import change_lang_router
from Command.about_command import about_com_router
from Command.help_command import help_command_router
from admin_section.admin_command import admin_router
from admin_section.see_admins import see_admins_router
from admin_section.see_admin_info import admin_info_router
from admin_section.add_admin import add_admin_router
from admin_section.delete_admin import delete_admin_router
from admin_section.see_users import see_users_router
from admin_section.see_all_channels import see_channels_router
from admin_section.add_channel import add_channel_router
from admin_section.see_channel_info import see_channel_router
from admin_section.delete_channel import delete_channel_router
from admin_section.see_all_films import see_films_router
from admin_section.add_movie import add_movie_router
from admin_section.see_movie_info import see_movie_info_router
from admin_section.delete_movie import delete_movie_router
from admin_section.see_users_number import see_users_number_router
from admin_section.send_message import send_msg_router
from .search_movie import search_movie_router


all_router = [
    start_com_router,
    change_lang_router,
    about_com_router,
    help_command_router,
    admin_router,
    see_admins_router,
    admin_info_router,
    add_admin_router,
    delete_admin_router,
    see_users_router,
    see_channels_router,
    add_channel_router,
    see_channel_router,
    delete_channel_router,
    see_films_router,
    add_movie_router,
    see_movie_info_router,
    delete_movie_router,
    see_users_number_router,
    search_movie_router,
    send_msg_router
]

from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.users_keyboards import main_menu
from text import MAIN_MENU_TEXT

menu_router = Router()

    #Возврат в главное меню
@menu_router.callback_query(F.data == 'back_menu')
async def get_back_to_menu(callback: CallbackQuery):
    await callback.message.edit_text(MAIN_MENU_TEXT, reply_markup = main_menu())
    await callback.answer()
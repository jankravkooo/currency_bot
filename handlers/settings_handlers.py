import asyncio
import sqlite3
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboards.users_keyboards import settings, select_region, main_menu
from config import DB_PATH
from keyboards.users_keyboards import regions
from text import MAIN_MENU_TEXT, SETTINGS_MENU, CHANGE_REGION, SELECT_REGION

settings_router = Router()

class ChangeOfRegion(StatesGroup):
    start = State()
    select = State()
    finish = State()


    #Меню настроек
@settings_router.callback_query(F.data == 'settings')
async def func_settings(callback: CallbackQuery):
    await callback.message.edit_text(SETTINGS_MENU, reply_markup = settings())

    #Изменение региона
@settings_router.callback_query(F.data == 'change_of_region')
async def change_of_region_func(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    user_id = callback.from_user.id
        #Узнаем регион пользователя из БД
    with sqlite3.connect(DB_PATH) as db: 
        cursor = db.cursor()
        cursor.execute('SELECT region FROM users WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()
        region = result[0]
        country = regions[region]
    await callback.message.edit_text(CHANGE_REGION.format(country), reply_markup = select_region())
    await state.set_state(ChangeOfRegion.select)

@settings_router.callback_query(ChangeOfRegion.select)
async def update_region(callback: CallbackQuery, state: FSMContext):
    code = callback.data
    country = regions[code]
    await state.update_data(region = code)
    user_id = callback.from_user.id
    data_state = await state.get_data()
    region = data_state.get('region')
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()
            cursor.execute('UPDATE users SET region = ? WHERE user_id = ?',(region, user_id))
            db.commit()
            await state.clear()
            await callback.message.edit_text(SETTINGS_MENU, reply_markup = settings())
            msg = await callback.message.answer(SELECT_REGION.format(country))
            await asyncio.sleep(2)
            await msg.delete()

    except sqlite3.Error:
        await callback.message.edit_text('Ошибка сохранения, попробуйте позже')
        await callback.answer()
        return

    #Обработка смены имени
@settings_router.callback_query(F.data == 'change_of_name')
async def change_of_name_func(callback: CallbackQuery):
    await callback.message.edit_text('В разработке', reply_markup = settings())
    
@settings_router.callback_query(F.data == 'back')
async def back(callback: CallbackQuery):
    await callback.message.edit_text(MAIN_MENU_TEXT, reply_markup = main_menu())
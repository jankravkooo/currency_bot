import asyncio
import sqlite3
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboards.users_keyboards import regions, choice_region, confirm_keyboard, main_menu, back_to_menu
from config import DB_PATH
from text import GREETING, CHOICE_REGION_TEXT, REGION_CONFIRM, MAIN_MENU_TEXT

start_router = Router()

class RegionState(StatesGroup):
    region = State()
    confirm = State()

    #Получение региона пользователя
def get_user_region(user_id):
    with sqlite3.connect(DB_PATH) as db:
        cursor = db.cursor()
        cursor.execute('SELECT region FROM users WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()
        return result[0] if result else None


    #Обработка команды старт, выбор региона
@start_router.message(Command('start'))
async def command_start(message: Message, state: FSMContext):
    await message.delete()
    await state.clear()
    await message.answer(GREETING, reply_markup = choice_region())
    await state.set_state(RegionState.region)

    #Обработка региона, подтверждение
@start_router.callback_query(RegionState.region, F.data.startswith('region_'))
async def get_region(callback: CallbackQuery, state: FSMContext):
    code = callback.data
    region_name = regions[code]
    await state.update_data(region = code)
    await callback.message.edit_text(REGION_CONFIRM.format(region_name), reply_markup = confirm_keyboard())
    await state.set_state(RegionState.confirm)

    #Обработка подтверждения, проверка на наличие user_id в БД
@start_router.callback_query(RegionState.confirm, F.data.in_(['yes','no']))
async def confirm_region(callback: CallbackQuery, state: FSMContext):
    data_callback = callback.data
    user_id = callback.from_user.id
    data_state = await state.get_data()
    region = data_state.get('region')
    subscribe_type = 'base'
    if data_callback == 'yes':
        try:
            with sqlite3.connect(DB_PATH) as db:
                cursor = db.cursor()
                cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
                result = cursor.fetchall()
                if not result:
                    cursor.execute('INSERT INTO users (user_id, region, subscribe_type) VALUES (?, ?, ?)', (user_id, region, subscribe_type))
                    msg = await callback.message.edit_text(CHOICE_REGION_TEXT)
                    await asyncio.sleep(5)
                    db.commit()
                else:
                    msg = await callback.message.answer('🦊 Ты уже зарегистрирован')
                    await asyncio.sleep(1)
                    await msg.delete()
        except sqlite3.Error:
            await callback.message.edit_text('Ошибка сохранения, попробуйте позже')
            await callback.answer()
            return
        await callback.message.edit_text(MAIN_MENU_TEXT, reply_markup = main_menu())
        await asyncio.sleep(1)
        await state.clear()
    else:
        await callback.message.edit_text('Давай выберем регион заново', reply_markup = choice_region())
        await state.set_state(RegionState.region)
    await callback.answer()

    #Заглушка на будущие кнопки
@start_router.callback_query(F.data == 'currency_crypto')
async def change_of_name_func(callback: CallbackQuery):
    await callback.message.edit_text('В разработке', reply_markup = back_to_menu())
@start_router.callback_query(F.data == 'notice')
async def change_of_name_func(callback: CallbackQuery):
    await callback.message.edit_text('В разработке', reply_markup = back_to_menu())
@start_router.callback_query(F.data == 'subscribe')
async def change_of_name_func(callback: CallbackQuery):
    await callback.message.edit_text('В разработке', reply_markup = back_to_menu())
@start_router.callback_query(F.data == 'converter')
async def change_of_name_func(callback: CallbackQuery):
    await callback.message.edit_text('В разработке', reply_markup = back_to_menu())

@start_router.message(F.text)
async def all_text(message: Message):
    await message.answer('🦊 Жми на кнопки или используй команды) 🤗')


import sqlite3
from aiogram import Router, F
from aiogram.types import CallbackQuery
from datetime import datetime
from keyboards.users_keyboards import back_to_menu
from api import get_rate_nbrb, get_rate_nbu, get_rate_nbg
from config import DB_PATH
from text import flags

currency_router = Router()

    #Получение региона пользователя
def get_user_region(user_id):
    with sqlite3.connect(DB_PATH) as db:
        cursor = db.cursor()
        cursor.execute('SELECT region FROM users WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()
        return result[0] if result else None

    #Обработка нажатия на получения курса в главном меню
@currency_router.callback_query(F.data == 'currency')
async def show_currency(callback: CallbackQuery):
    user_id = callback.from_user.id
    user_region = get_user_region(user_id)

        #НБРБ - Беларусь
    if user_region == 'region_BY':
        flag = flags.get('BY', '')
        usd = await get_rate_nbrb('USD')
        eur = await get_rate_nbrb('EUR')
        gel = await get_rate_nbrb('GEL')
        uah = await get_rate_nbrb('UAH')
        date_from_api = usd[1].split('T')[0] #Получение даты
        year, month, day = date_from_api.split('-')
        normal_date = f'{day}.{month}.{year}'

        if usd is None or eur is None or gel is None:
            await callback.message.edit_text('Не удалось получить курс\n' \
                                            'Повторите попытку позже', reply_markup = back_to_menu())
            await callback.answer()
            return
        else: 
            await callback.message.edit_text(f'{flag} Национальный банк Беларуси\n\n\n'\
                                            f'{flags.get('US',)} 1 USD: {usd[0]} BYN\n' \
                                            f'{flags.get('EU',)} 1 EUR: {eur[0]} BYN\n' \
                                            f'{flags.get('GE',)} 10 GEL: {gel[0]} BYN\n'\
                                            f'{flags.get('UA',)} 100 UAH: {uah[0]} BYN\n\n\n'\
                                            f'Курсы валют на дату: {normal_date}',
                                            reply_markup = back_to_menu())
            
        #НБУ - Украина
    elif user_region == 'region_UA':
        try:
            rates, date = await get_rate_nbu()
            flag = flags.get('UA', '')
            usd = rates.get('USD')
            eur = rates.get('EUR')
            gel = rates.get('GEL')
            if usd is None or eur is None or gel is None:
                await callback.message.edit_text('Не удалось получить курс\n' \
                                                'Повторите попытку позже', reply_markup = back_to_menu())
                await callback.answer()
                return
            else:
                await callback.message.edit_text(f'{flag} Национальный банк Украины \n\n\n'\
                                                f'{flags.get('US',)} USD: {usd} UAH (за 1)\n'\
                                                f'{flags.get('EU',)} EUR: {eur} UAH (за 1)\n'\
                                                f'{flags.get('GE',)} GEL: {gel} UAH (за 1)\n\n\n'\
                                                f'Курсы валют на дату: {date}\n\n'\
                                                '(До 15:30 будет указана цена на сегодня, после 15:30 цена будет указана на следующий рабочий день, обращайте внимание на дату) ',
                                                reply_markup = back_to_menu())
        except TypeError:
            await callback.message.edit_text('Не удалось получить курс\n' \
                                            'Повторите попытку позже', reply_markup = back_to_menu())

        #НБГ - Грузия
    elif user_region == 'region_GE':
        try:
            from datetime import date
            today = date.today()
            rates = await get_rate_nbg(date = today)
            format_today = today.strftime('%d.%m.%Y')
            flag = flags.get('GE', '')
            usd = rates.get('USD')
            eur = rates.get('EUR')
            byn = rates.get('BYN')
            uah = rates.get('UAH')
            if usd is None or eur is None:
                await callback.message.edit_text('Не удалось получить курс\n' \
                                                'Повторите попытку позже', reply_markup = back_to_menu())
                await callback.answer()
                return
            else:
                await callback.message.edit_text(f'{flag} Национальный банк Грузии \n\n\n'\
                                                f'{flags.get('US',)} 1 USD: {usd} GEL\n'\
                                                f'{flags.get('EU',)} 1 EUR: {eur} GEL\n'\
                                                f'{flags.get('BY',)} 1 BYN: {byn} GEL\n'\
                                                f'{flags.get('UA',)} 1 UAH: {uah} GEL\n\n\n'\
                                                f'Курсы валют на дату: {format_today}',
                                                reply_markup = back_to_menu())
        except TypeError:
            await callback.message.edit_text('Не удалось получить курс\n' \
                                            'Повторите попытку позже', reply_markup = back_to_menu())
    await callback.answer()
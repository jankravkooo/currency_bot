from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

regions = {
    'region_BY': 'Беларусь',
    'region_UA': 'Украина',
    'region_GE': 'Грузия'
}

confirm = {
    'yes': 'Да',
    'no': 'Нет'
}

menu_base = {
    'currency': 'Курс валют',
    'currency_crypto': 'Курс криптовалют',
    'converter': 'Конвертер валют',
    'subscribe': 'Подписки',
    'notice': 'Уведомления',
    'settings': 'Настройки'
}

setting_menu = {
    'change_of_region': 'Смена региона',
    'change_of_name': 'Смена имени',
    'back': 'Назад'
}

    #Создание клавиатуры при помощи словарей
def make_keyboard(buttons: dict, columns: int = 1):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    row = []
    for i, (callback_data, text) in enumerate(buttons.items()):
        row.append(InlineKeyboardButton(text = text, callback_data = callback_data))
        if (i + 1) % columns == 0 or i == len(buttons) - 1:
            keyboard.inline_keyboard.append(row)
            row = []
    return keyboard

    #
def back_to_menu():
    return InlineKeyboardMarkup(inline_keyboard = [
        [InlineKeyboardButton(text = 'В главное меню', callback_data = 'back_menu')]
    ])

def choice_region():
    return make_keyboard(regions, columns = 1)

def confirm_keyboard():
    return make_keyboard(confirm, columns = 1)

def main_menu():
    return make_keyboard(menu_base, columns = 1)

def settings():
    return make_keyboard(setting_menu, columns = 1)

def select_region():
    return make_keyboard(regions, columns = 1)
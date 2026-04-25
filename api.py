import aiohttp

    #Получение курса с НБРБ (Беларусь)
async def get_rate_nbrb(currency_rate: str):
    url = f'https://api.nbrb.by/exrates/rates/{currency_rate}?parammode=2'
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers = headers) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    rate = data['Cur_OfficialRate']
                    date = data['Date']
                    return rate, date
                else:
                    return None
    except:
        return None
    
    #Получение курса с НБУ (Украина)
async def get_rate_nbu():
    url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as resp:
            try:
                if resp.status == 200:
                    data = await resp.json()
                    rates = {}
                    date = data[0]['exchangedate']
                    for item in data:
                        rates[item['cc']] = item['rate']
                    return rates, date
                else:
                    return None
            except:
                return None

    #Получение курса с НБГ (Грузия)
async def get_rate_nbg(date):
    url = f'https://nbg.gov.ge/gw/api/ct/monetarypolicy/currencies/en/json/?date={date}'
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    async with aiohttp.ClientSession() as session: # Создаем сессию и сохраняем ее в переменную
        async with session.get(url, headers = headers) as response: # Отправляем запрос по адресу и сохраняем его в переменную
            try:
                if response.status == 200:
                    data = await response.json() # Ждем результат и преобразуем JSON-ответ в Python-объект (список/словарь)
                    first = data[0] # Получаем первый объект списка data
                    cur = first['currencies'] # Список валют
                    all_rates = {} # Создаем пустой словарь
                    for currency in cur: # Проходим циклом по списку валют
                        code = currency['code'] # Получаем каждое значение code
                        rate = currency['rate'] # Получаем каждое значение rate
                        quantity = currency['quantity'] # 
                        all_rates[code] = rate/quantity # Записываем в словарь
                    return all_rates #
                else:
                    return None
            except:
                return None
            


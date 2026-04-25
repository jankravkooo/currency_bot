import os
import logging
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from database.dbcreate import init_db
import asyncio
from menu_handlers import menu_router
from handlers.settings_handlers import settings_router
from handlers.start_handlers import start_router
from handlers.currency_handlers import currency_router

load_dotenv()

def setup_logging():
    """Создаёт папку для логов и настраивает логирование"""
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        print(f"Создана папка: {log_dir}")
    
    # Настройка логирования
    log_file = os.path.join(log_dir, "bot.log")
    
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info("Бот запускается...")

setup_logging()
logger = logging.getLogger(__name__)

Token = getenv("BOT_TOKEN")
dp = Dispatcher()
dp.include_routers(
    start_router,
    currency_router,
    menu_router,
    settings_router
)

async def main():
    try:

        init_db()
        logger.info("База данных инициализирована")
        
        bot = Bot(token=Token)
        logger.info("Бот запущен")
        await dp.start_polling(bot)
        
    except Exception as e:
        logger.critical(f"Критическая ошибка: {e}")
    finally:
        await bot.delete_webhook(drop_pending_updates=True)
        logger.info("Бот остановлен")

if __name__ == '__main__':
    asyncio.run(main())
from aiogram import Bot, Dispatcher

# Импортируем хэндлеры и команды для регистрации
from core.bot import (
    commands,  # noqa: F401
    handlers,  # noqa: F401
)

# Импортируем router
from core.bot.router import router
from core.settings import settings

# Инициализация бота и диспетчера
bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

# Регистрируем router в диспетчере
dp.include_router(router)

__all__ = ["bot", "dp", "router"]

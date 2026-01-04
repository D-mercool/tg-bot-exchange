from aiogram.filters import Command
from aiogram.types import Message

from core.bot.router import router


@router.message(Command("start"))
async def cmd_start(message: Message) -> None:
    """Обработчик команды /start."""
    await message.answer(
        "Привет! Я бот для конвертации валют.\n\n"
        "Отправь мне количество долларов (USD), и я конвертирую их в рубли (RUB).\n\n"
        "Пример: 100 или 100.5"
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    """Обработчик команды /help."""
    await message.answer(
        "Как использовать бота:\n\n"
        "Просто отправь мне число - количество долларов для конвертации.\n\n"
        "Примеры:\n"
        "• 100\n"
        "• 50.5\n"
        "• 1000\n\n"
        "Команды:\n"
        "/start - начать работу\n"
        "/help - показать эту справку"
    )


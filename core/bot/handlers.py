import logging

from aiogram import F
from aiogram.types import Message

from core.bot.router import router
from core.service import convert_usd_to_rub

logger = logging.getLogger(__name__)


@router.message(F.text.regexp(r"^\d+(\.\d+)?$"))
async def handle_amount(message: Message) -> None:
    """Обработчик сообщений с числом (количество долларов)."""
    if not message.text:
        return
    try:
        amount_usd = float(message.text)

        if amount_usd <= 0:
            await message.answer("Пожалуйста, введите положительное число.")
            return

        # Показываем, что бот обрабатывает запрос
        await message.answer("⏳ Конвертирую...")

        # Выполняем конвертацию
        amount_rub = await convert_usd_to_rub(amount_usd)

        # Отправляем результат
        await message.answer(f"💱 Конвертация:\n\n{amount_usd:,.2f} USD = {amount_rub:,.2f} RUB")
    except ValueError as e:
        logger.error(f"Ошибка при конвертации: {e}")
        await message.answer("❌ Произошла ошибка при конвертации. Пожалуйста, попробуйте позже.")
    except Exception as e:
        logger.error(f"Неожиданная ошибка: {e}")
        await message.answer("❌ Произошла непредвиденная ошибка. Пожалуйста, попробуйте позже.")


@router.message()
async def handle_other(message: Message) -> None:
    """Обработчик всех остальных сообщений."""
    await message.answer(
        "Пожалуйста, отправьте число (количество долларов) или используйте /help для справки."
    )


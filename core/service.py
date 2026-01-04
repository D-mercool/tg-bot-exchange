import aiohttp

from core.const import (
    ALT_BANK_URL,
    ALT_CURRENCY_FROM,
    ALT_CURRENCY_TO,
    ALT_DATE_FROM,
    ALT_TYPE_ID,
    KORONAPAY_PAID_NOTIFICATION_ENABLED,
    KORONAPAY_PAYMENT_METHOD,
    KORONAPAY_RECEIVING_COUNTRY_ID,
    KORONAPAY_RECEIVING_CURRENCY_ID,
    KORONAPAY_RECEIVING_METHOD,
    KORONAPAY_SENDING_COUNTRY_ID,
    KORONAPAY_SENDING_CURRENCY_ID,
    KORONAPAY_URL,
)


async def convert_usd_to_rub(amount_usd: float) -> float:
    """
    Конвертирует доллары в рубли через промежуточную конвертацию в тенге.

    Args:
        amount_usd: Количество долларов для конвертации

    Returns:
        Количество рублей после конвертации

    Raises:
        aiohttp.ClientError: При ошибках HTTP запросов
        ValueError: При некорректных данных в ответах API
    """
    async with aiohttp.ClientSession() as session:
        # Шаг 1: Получаем курс USD -> KZT
        params: dict[str, str] = {
            "dateFrom": ALT_DATE_FROM,
            "currencyFrom": ALT_CURRENCY_FROM,
            "currencyTo": ALT_CURRENCY_TO,
            "typeId": ALT_TYPE_ID,
        }
        async with session.get(ALT_BANK_URL, params=params) as response:
            response.raise_for_status()
            data = await response.json()
            if not data or "buyingSum" not in data[0]:
                raise ValueError("Не удалось получить курс USD -> KZT")
            buying_sum = float(data[0]["buyingSum"])
            amount_kzt = amount_usd * buying_sum

        # Шаг 2: Получаем курс KZT -> RUB
        koronapay_params: dict[str, str | int | bool] = {
            "sendingCountryId": KORONAPAY_SENDING_COUNTRY_ID,
            "sendingCurrencyId": KORONAPAY_SENDING_CURRENCY_ID,
            "receivingCountryId": KORONAPAY_RECEIVING_COUNTRY_ID,
            "receivingCurrencyId": KORONAPAY_RECEIVING_CURRENCY_ID,
            "paymentMethod": KORONAPAY_PAYMENT_METHOD,
            "receivingMethod": KORONAPAY_RECEIVING_METHOD,
            "paidNotificationEnabled": KORONAPAY_PAID_NOTIFICATION_ENABLED,
            "receivingAmount": int(amount_kzt),
        }
        async with session.get(KORONAPAY_URL, params=koronapay_params) as response:
            response.raise_for_status()
            data = await response.json()
            if not data or "sendingAmount" not in data[0]:
                raise ValueError("Не удалось получить курс KZT -> RUB")
            amount_rub = float(data[0]["sendingAmount"])

        return amount_rub

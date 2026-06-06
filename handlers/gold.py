from aiogram import Router
from aiogram.types import Message

from services.sheets import get_bonus_confirmed, get_multiplier, get_user_code, get_user_info

from keyboards.main import gold_keyboard
from keyboards.main import gold_pass_keyboard

from services.sheets import get_user_card_type

router = Router()


@router.message(lambda m: m.text == "👑 Gold Pass")
async def gold_pass(message: Message):

    card_type = get_user_card_type(
        message.from_user.id
    )

    print("GOLD PASS CHECK:", message.from_user.id)
    print("CARD TYPE:", card_type)

    if card_type != "Gold":

        await message.answer(
            "⛔ Gold Pass доступен только владельцам Gold-карт."
        )
        return

    await message.answer(
        "👑 Gold Pass\n\n"
        "Премиальная программа CyberZone.\n\n"
        "Здесь доступны ваши эксклюзивные привилегии, информация о розыгрышах и преимуществах Gold-карты.\n\n"
        "Выберите интересующий раздел.",
        reply_markup=gold_pass_keyboard
    )


@router.message(lambda m: m.text == "🏆 Розыгрыши")
async def giveaways(message: Message):

    telegram_id = message.from_user.id

    card_type = get_user_card_type(
        telegram_id
    )

    multiplier = get_multiplier(
        telegram_id
    )

    if card_type == "Gold":

        text = (
            "🏆 Розыгрыши CyberZone\n\n"
            "🎁 Основной розыгрыш\n\n"
            "Будет разыграно 10 призовых мест:\n\n"
            "🏆 5 призов от CyberZone\n"
            "🎁 5 призов от партнёров клуба\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "🎯 Главный приз\n\n"
            f"Ваш коэффициент участия: x{multiplier}\n\n"
            "🥇 Gold = x5 (x10 после подтверждения бонуса)\n"
            "🥈 Silver = x2 (x4 после подтверждения бонуса)\n"
            "🥉 Bronze = x1 (x2 после подтверждения бонуса)\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "👑 VIP Gold Draw\n\n"
            "Вы автоматически участвуете в отдельном VIP-розыгрыше.\n\n"
            "🏆 VIP приз №1\n"
            "🏆 VIP приз №2\n"
            "🏆 VIP приз №3"
        )

    elif card_type == "Silver":

        text = (
            "🏆 Розыгрыши CyberZone\n\n"
            "🎁 Основной розыгрыш\n\n"
            "Будет разыграно 10 призовых мест:\n\n"
            "🏆 5 призов от CyberZone\n"
            "🎁 5 призов от партнёров клуба\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "🎯 Главный приз\n\n"
            f"Ваш коэффициент участия: x{multiplier}\n\n"
            "🥈 Silver увеличивает вероятность победы.\n\n"
            "После подтверждения бонуса коэффициент станет x4."
        )

    elif card_type == "Bronze":

        text = (
            "🏆 Розыгрыши CyberZone\n\n"
            "🎁 Основной розыгрыш\n\n"
            "Будет разыграно 10 призовых мест:\n\n"
            "🏆 5 призов от CyberZone\n"
            "🎁 5 призов от партнёров клуба\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "🎯 Главный приз\n\n"
            f"Ваш коэффициент участия: x{multiplier}\n\n"
            "После подтверждения бонуса коэффициент станет x2."
        )

    else:

        text = (
            "Для участия в розыгрышах необходимо активировать карту CyberZone."
        )

    await message.answer(text)

@router.message(lambda m: m.text == "🎁 Мои бонусы")
async def my_bonus(message: Message):

    telegram_id = message.from_user.id

    card_type = get_user_card_type(
        telegram_id
    )

    user = get_user_info(
        telegram_id
    )

    multiplier = get_multiplier(
        telegram_id
    )

    confirmed = get_bonus_confirmed(
        telegram_id
    )

    card_code = get_user_code(
        telegram_id
    )

    activation_date = "-"

    if user:

        activation_date = user.get(
            "Activated",
            "-"
        )

    if confirmed:

        bonus_status = (
            "✅ Подтвержден администратором"
        )

        if card_type == "Gold":

            confirm_text = (
                "🔥 Максимальный коэффициент участия уже активирован.\n"
                "Ваш шанс на победу увеличен до x10."
            )

        elif card_type == "Silver":

            confirm_text = (
                "🔥 Ваш коэффициент участия уже увеличен до x4."
            )

        else:

            confirm_text = (
                "🔥 Ваш коэффициент участия уже увеличен до x2."
            )

    else:

        bonus_status = (
            "⏳ Ожидает подтверждения"
        )

        if card_type == "Gold":

            confirm_text = (
                "🔥 После подтверждения коэффициент участия увеличится:\n"
                "x5 → x10"
            )

        elif card_type == "Silver":

            confirm_text = (
                "🔥 После подтверждения коэффициент участия увеличится:\n"
                "x2 → x4"
            )

        else:

            confirm_text = (
                "🔥 После подтверждения коэффициент участия увеличится:\n"
                "x1 → x2"
            )

    if card_type == "Gold":

        text = (
            "🥇 Gold Card\n\n"
            f"🎟 Текущий коэффициент участия: x{multiplier}\n\n"
            f"📌 Статус бонуса:\n"
            f"{bonus_status}\n\n"
            f"🔑 Код для подтверждения бонуса:\n"
            f"{card_code}\n\n"
            f"📅 Дата активации:\n"
            f"{activation_date}\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "🎁 Ваши преимущества:\n\n"
            "• +60 минут при покупке от 2 часов игры\n"
            "• Участие в основном розыгрыше\n"
            "• Участие в VIP-розыгрыше\n"
            "• Доступ к разделу Gold Pass\n"
            "• Максимальный базовый шанс на главный приз\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "🏆 Как увеличить шанс участия?\n\n"
            "1️⃣ Используйте бонус в CyberZone\n"
            "2️⃣ Покажите этот код администратору\n"
            "3️⃣ Администратор подтвердит использование бонуса\n\n"
            f"{confirm_text}"
        )

    elif card_type == "Silver":

        text = (
            "🥈 Silver Card\n\n"
            f"🎟 Текущий коэффициент участия: x{multiplier}\n\n"
            f"📌 Статус бонуса:\n"
            f"{bonus_status}\n\n"
            f"🔑 Код для подтверждения бонуса:\n"
            f"{card_code}\n\n"
            f"📅 Дата активации:\n"
            f"{activation_date}\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "🎁 Ваши преимущества:\n\n"
            "• +60 минут при покупке от 2 часов игры\n"
            "• Повышенный шанс на главный приз\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "Используйте бонус в клубе и покажите код администратору.\n\n"
            f"{confirm_text}"
        )

    elif card_type == "Bronze":

        text = (
            "🥉 Bronze Card\n\n"
            f"🎟 Текущий коэффициент участия: x{multiplier}\n\n"
            f"📌 Статус бонуса:\n"
            f"{bonus_status}\n\n"
            f"🔑 Код для подтверждения бонуса:\n"
            f"{card_code}\n\n"
            f"📅 Дата активации:\n"
            f"{activation_date}\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "🎁 Ваши преимущества:\n\n"
            "• +30 минут при покупке от 1 часа игры\n"
            "• Участие в основном розыгрыше\n\n"
            "━━━━━━━━━━━━━━\n\n"
            "Используйте бонус в клубе и покажите код администратору.\n\n"
            f"{confirm_text}"
        )

    else:

        text = (
            "Сначала активируйте карту CyberZone."
        )

    await message.answer(text)


@router.message(lambda m: m.text == "🏆 VIP-розыгрыш")
async def vip(message: Message):

    card_type = get_user_card_type(
        message.from_user.id
    )

    if card_type != "Gold":
        return

    await message.answer(
        "👑 VIP Gold Draw\n\n"
        "Участвуют только владельцы Gold-карт.\n\n"
        "Этот розыгрыш проводится дополнительно к основному розыгрышу CyberZone.\n\n"
        "🏆 VIP приз №1\n"
        "🏆 VIP приз №2\n"
        "🏆 VIP приз №3\n\n"
        "━━━━━━━━━━━━━━\n\n"
        "В основном розыгрыше участвуют все карты.\n"
        "В VIP Gold Draw участвуют только Gold-карты.\n\n"
        "✅ Ваш статус: допущен к участию."
    )


@router.message(lambda m: m.text == "🎯 Главный приз")
async def main_prize(message: Message):

    card_type = get_user_card_type(
        message.from_user.id
    )

    if card_type != "Gold":
        return

    await message.answer(
        "🎯 Главный приз\n\n"
        "Среди всех участников будет разыгран отдельный суперприз.\n\n"
        "Ваш коэффициент участия:\n\n"
        "🥇 Gold — x5\n\n"
        "Для сравнения:\n"
        "🥈 Silver — x2\n"
        "🥉 Bronze — x1\n\n"
        "Gold даёт максимальную вероятность победы в главном розыгрыше."
    )


@router.message(lambda m: m.text == "📋 Мои привилегии")
async def privileges(message: Message):

    card_type = get_user_card_type(
        message.from_user.id
    )

    if card_type != "Gold":
        return

    await message.answer(
        "📋 Привилегии Gold\n\n"
        "✅ +60 минут при покупке от 2 часов игры\n\n"
        "✅ Коэффициент участия x5\n\n"
        "✅ Участие в VIP-розыгрыше\n\n"
        "✅ Доступ к Gold Pass"
    )


@router.message(lambda m: m.text == "⭐ Статус Gold")
async def gold_status(message: Message):

    card_type = get_user_card_type(
        message.from_user.id
    )

    if card_type != "Gold":
        return

    await message.answer(
        "⭐ Статус Gold\n\n"
        "Ваш текущий статус: Gold\n\n"
        "🎟 Коэффициент участия: x5\n\n"
        "🏆 VIP-розыгрыш: доступен\n\n"
        "👑 Gold Pass: активен"
    )


@router.message(lambda m: m.text == "📍 Как добраться")
async def location(message: Message):

    await message.answer(
        "📍 CyberZone Daugavpils\n\n"
        "Улица Лачплеша 39B\n"
        "Даугавпилс, Латвия\n\n"
        "Мы находимся в удобной части города.\n\n"
        "Для построения маршрута используйте Google Maps или Apple Maps."
    )


@router.message(lambda m: m.text == "💬 Контакты")
async def contacts(message: Message):

    await message.answer(
        "📞 Контакты CyberZone\n\n"
        "📍 Адрес:\n"
        "Улица Лачплеша 39B\n"
        "Даугавпилс, Латвия\n\n"
        "☎ Телефон:\n"
        "+371 27210222\n\n"
        "📧 E-mail:\n"
        "info@cyberzone.lv\n\n"
        "🤖 Бронирование ПК:\n"
        "@CyberZoneD_reservationBot\n\n"
        "Для быстрого бронирования используйте Telegram-бота."
    )


@router.message(lambda m: m.text == "⬅ Назад")
async def back(message: Message):

    await message.answer(
        "Главное меню CyberZone",
        reply_markup=gold_keyboard
    )
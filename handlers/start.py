from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from services.sheets import get_user_card_type

from keyboards.main import user_keyboard
from keyboards.main import gold_keyboard

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):

    card_type = get_user_card_type(
        message.from_user.id
    )

    print("START USER:", message.from_user.id)
    print("CARD:", card_type)

    if card_type == "Gold":

        await message.answer(
            "Добро пожаловать в CyberZone 👑",
            reply_markup=gold_keyboard
        )

        return

    elif card_type in ["Bronze", "Silver"]:

        await message.answer(
            "Добро пожаловать в CyberZone 🎮",
            reply_markup=user_keyboard
        )

        return

    await message.answer(
    "🎮 Добро пожаловать в CyberZone!\n\n"
    "Активируйте карту и начните получать бонусы за игру.\n\n"
    "🎁 После активации вы получите:\n"
    "• Игровые бонусы CyberZone\n"
    "• Участие в основных розыгрышах призов\n"
    "• Повышенные шансы на победу\n"
    "• Доступ к дополнительным привилегиям карты\n\n"
    "🏆 Чем активнее вы используете карту, тем выше ваши шансы в розыгрышах.\n\n"
    "👑 Владельцы Gold-карт дополнительно участвуют в отдельном VIP-розыгрыше.\n\n"
    "📌 Введите код с карты для активации."
)
from aiogram.types import KeyboardButton
from aiogram.types import ReplyKeyboardMarkup


admin_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="📊 Статистика"
            ),
            KeyboardButton(
                text="🏆 Победители"
            )
        ],
        [
            KeyboardButton(
                text="🔍 Поиск кода"
            ),
            KeyboardButton(
                text="✅ Бонус"
            )
        ],
        [
            KeyboardButton(
                text="🎲 Основной"
            ),
            KeyboardButton(
                text="👑 VIP"
            )
        ]
    ],
    resize_keyboard=True,
    is_persistent=True
)


back_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="⬅ Назад"
            )
        ]
    ],
    resize_keyboard=True,
    is_persistent=True
)
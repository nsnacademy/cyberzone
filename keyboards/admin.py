from aiogram.types import ReplyKeyboardMarkup
from aiogram.types import KeyboardButton


admin_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="📋 Последние активации"
            )
        ],
        [
            KeyboardButton(
                text="📊 Статистика"
            )
        ],
        [
            KeyboardButton(
                text="📊 Участники розыгрыша"
            )
        ],
        [
            KeyboardButton(
                text="🔍 Поиск кода"
            )
        ],
        [
            KeyboardButton(
                text="✅ Подтвердить бонус"
            )
        ],
        [
            KeyboardButton(
                text="🎲 Провести основной розыгрыш"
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
from aiogram.types import ReplyKeyboardMarkup
from aiogram.types import KeyboardButton


user_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🎁 Мои бонусы"),
            KeyboardButton(text="🏆 Розыгрыши")
        ],
        [
            KeyboardButton(text="📍 Как добраться"),
            KeyboardButton(text="📞 Контакты")
        ]
    ],
    resize_keyboard=True
)


gold_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🎁 Мои бонусы"),
            KeyboardButton(text="🏆 Розыгрыши")
        ],
        [
            KeyboardButton(text="👑 Gold Pass")
        ],
        [
            KeyboardButton(text="📍 Как добраться"),
            KeyboardButton(text="📞 Контакты")
        ]
    ],
    resize_keyboard=True
)


gold_pass_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🏆 VIP-розыгрыш"),
            KeyboardButton(text="🎯 Главный приз")
        ],
        [
            KeyboardButton(text="📋 Привилегии"),
            KeyboardButton(text="⭐ Статус Gold")
        ],
        [
            KeyboardButton(text="⬅ Назад")
        ]
    ],
    resize_keyboard=True
)
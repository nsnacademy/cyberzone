from aiogram import Router
from aiogram.types import Message

from services.sheets import activate_code

from keyboards.main import gold_keyboard
from keyboards.main import user_keyboard

router = Router()


@router.message()
async def code_handler(message: Message):

    print("\n===================================")
    print("CODE HANDLER START")
    print("TEXT:", message.text)
    print("USER ID:", message.from_user.id)
    print("USERNAME:", message.from_user.username)
    print("===================================")

    try:

        code = message.text.strip().upper()

        print("CODE:", code)

        result = activate_code(
            code,
            message.from_user.id,
            message.from_user.username or "unknown"
        )

        print("ACTIVATE_CODE RESULT:")
        print(result)

        if not result["success"]:

            print("ACTIVATION FAILED")

            await message.answer(
                result["message"]
            )

            return

        print("ACTIVATION SUCCESS")
        print("CARD TYPE:", result["card_type"])

        card_type = result["card_type"]

        if card_type == "Bronze":

            await message.answer(
                "🥉 Карта Bronze активирована\n\n"
                "🎟 Шанс на главный приз: x1\n\n"
                "Специальное предложение действует 72 часа с момента активации:\n\n"
                "• +30 минут при покупке от 1 часа игры\n\n"
                "После окончания спецпериода до 15 июня:\n\n"
                "• +30 минут при покупке от 2 часов игры\n\n"
                "Для просмотра бонусов используйте меню бота.",
                reply_markup=user_keyboard
            )

        elif card_type == "Silver":

            await message.answer(
                "🥈 Карта Silver активирована\n\n"
                "🎟 Шанс на главный приз: x2\n\n"
                "Специальное предложение действует 72 часа с момента активации:\n\n"
                "• +60 минут при покупке от 2 часов игры\n\n"
                "После окончания спецпериода до 15 июня:\n\n"
                "• +60 минут при покупке от 3 часов игры\n\n"
                "Для просмотра бонусов используйте меню бота.",
                reply_markup=user_keyboard
            )

        elif card_type == "Gold":

            await message.answer(
                "🥇 Карта Gold активирована\n\n"
                "🎟 Шанс на главный приз: x5\n\n"
                "🏆 Вы автоматически участвуете в VIP-розыгрыше\n\n"
                "Специальное предложение действует 72 часа с момента активации:\n\n"
                "• +60 минут при покупке от 2 часов игры\n\n"
                "После окончания спецпериода до 15 июня:\n\n"
                "• +60 минут при покупке от 3 часов игры\n\n"
                "👑 Вам доступен раздел Gold Pass.",
                reply_markup=gold_keyboard
            )

        else:

            await message.answer(
                "Карта активирована."
            )

        print("MESSAGE SENT SUCCESSFULLY")

    except Exception as e:

        print("\n!!!!!!!! ERROR IN CODE_HANDLER !!!!!!!!")
        print(type(e).__name__)
        print(str(e))
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")

        await message.answer(
            f"Ошибка:\n{type(e).__name__}\n\n{e}"
        )
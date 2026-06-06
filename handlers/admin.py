from aiogram import Bot, Router
from aiogram.filters import Command
from aiogram.types import Message

from config import BOT_TOKEN
from services.sheets import get_winners_history, is_admin

from services.sheets import get_stats
from services.sheets import get_code_info
from services.sheets import confirm_bonus_by_code

from services.sheets import get_prize_by_place

from services.sheets import get_raffle_users
from services.sheets import save_raffle_winner

from services.sheets import get_raffle_stats

from keyboards.admin import admin_keyboard
from keyboards.admin import back_keyboard

router = Router()

waiting_for_code = set()
waiting_for_bonus = set()


@router.message(Command("admin"))
async def admin_panel(message: Message):

    if not is_admin(message.from_user.id):

        await message.answer(
            "⛔ Доступ запрещен"
        )
        return

    waiting_for_code.discard(
        message.from_user.id
    )

    waiting_for_bonus.discard(
        message.from_user.id
    )

    await message.answer(
        "🛠 Админ-панель",
        reply_markup=admin_keyboard
    )





@router.message(lambda m: m.text == "📊 Статистика")
async def stats(message: Message):

    if not is_admin(message.from_user.id):
        return

    stats_data = get_stats()

    raffle_data = get_raffle_stats()

    users = get_raffle_users()

    text = (
        "📊 CyberZone Статистика\n\n"
        "━━━━━━━━━━━━━━\n\n"
        "👥 Участники розыгрыша\n\n"
        f"Всего: {raffle_data['total']}\n\n"
        f"🥉 Bronze: {raffle_data['bronze']}\n"
        f"🥈 Silver: {raffle_data['silver']}\n"
        f"🥇 Gold: {raffle_data['gold']}\n\n"
        f"✅ Использовали бонус:\n"
        f"{raffle_data['confirmed']}\n\n"
        "━━━━━━━━━━━━━━\n\n"
        "🎟 Последние участники\n\n"
    )

    for user in users[-10:]:

        username = user["username"]

        if not username:
            username = user["telegram_id"]

        text += (
            f"@{username} — "
            f"{user['card_type']} "
            f"(x{user['multiplier']})\n"
        )

    text += (
        "\n━━━━━━━━━━━━━━\n\n"
        "📦 Активации карт\n\n"
        f"Всего активаций: {stats_data['total']}\n\n"
        f"🥉 Bronze: {stats_data['bronze']}\n"
        f"🥈 Silver: {stats_data['silver']}\n"
        f"🥇 Gold: {stats_data['gold']}"
    )

    await message.answer(
        text,
        reply_markup=back_keyboard
    )




@router.message(lambda m: m.text == "🔍 Поиск кода")
async def find_code(message: Message):

    if not is_admin(message.from_user.id):
        return

    waiting_for_bonus.discard(
        message.from_user.id
    )

    waiting_for_code.add(
        message.from_user.id
    )

    await message.answer(
        "🔍 Введите код для проверки.",
        reply_markup=back_keyboard
    )


@router.message(lambda m: m.text == "✅ Бонус")
async def confirm_bonus(message: Message):

    if not is_admin(message.from_user.id):
        return

    waiting_for_code.discard(
        message.from_user.id
    )

    waiting_for_bonus.add(
        message.from_user.id
    )

    await message.answer(
        "✅ Введите код клиента для подтверждения бонуса.",
        reply_markup=back_keyboard
    )


@router.message(lambda m: m.text == "⬅ Назад")
async def back_to_admin(message: Message):

    if not is_admin(message.from_user.id):
        return

    waiting_for_code.discard(
        message.from_user.id
    )

    waiting_for_bonus.discard(
        message.from_user.id
    )

    await message.answer(
        "🛠 Админ-панель",
        reply_markup=admin_keyboard
    )


@router.message(
    lambda m: (
        is_admin(m.from_user.id)
        and m.from_user.id in waiting_for_bonus
    )
)
async def process_bonus_confirm(message: Message):

    code = message.text.strip().upper()

    print("\n========== BONUS CONFIRM ==========")
    print("ADMIN:", message.from_user.id)
    print("CODE:", code)

    result = confirm_bonus_by_code(
        code
    )

    waiting_for_bonus.discard(
        message.from_user.id
    )

    if result is False:

        print("BONUS CONFIRM FAILED")

        await message.answer(
            "❌ Код не найден или пользователь не найден.",
            reply_markup=back_keyboard
        )
        return

    if result == "ALREADY_CONFIRMED":

        print("BONUS ALREADY CONFIRMED")

        await message.answer(
            "⚠️ Бонус уже подтверждён ранее.",
            reply_markup=back_keyboard
        )
        return

    print("BONUS CONFIRMED")
    print("NEW MULTIPLIER:", result)

    await message.answer(
        f"✅ Бонус подтверждён.\n\n"
        f"Новый коэффициент участия: x{result}",
        reply_markup=back_keyboard
    )


@router.message(
    lambda m: (
        is_admin(m.from_user.id)
        and m.from_user.id in waiting_for_code
    )
)
async def process_find_code(message: Message):

    print("\n========== ADMIN SEARCH ==========")
    print("TEXT:", message.text)
    print("USER:", message.from_user.id)

    code = message.text.strip().upper()

    print("SEARCH CODE:", code)

    info = get_code_info(code)

    if not info:

        print("CODE NOT FOUND")

        waiting_for_code.discard(
            message.from_user.id
        )

        await message.answer(
            "❌ Код не найден.",
            reply_markup=back_keyboard
        )
        return

    print("CODE FOUND:", info)

    status = str(
        info.get(
            "Status",
            ""
        )
    ).upper()

    if status == "USED":

        text = (
            f"🔎 Информация по коду\n\n"
            f"Код: {info.get('Code', '-')}\n"
            f"Карта: {info.get('Card_Type', '-')}\n"
            f"Статус: USED\n\n"
            f"Telegram ID: {info.get('Telegram_ID', '-')}\n"
            f"Username: {info.get('Username', '-')}\n\n"
            f"Дата активации:\n"
            f"{info.get('Activation_Date', '-')}"
        )

    else:

        text = (
            f"🔎 Информация по коду\n\n"
            f"Код: {info.get('Code', '-')}\n"
            f"Карта: {info.get('Card_Type', '-')}\n"
            f"Статус: NEW\n\n"
            f"Код ещё не активирован."
        )

    waiting_for_code.discard(
        message.from_user.id
    )

    print("EXIT SEARCH MODE")

    await message.answer(
        text,
        reply_markup=back_keyboard
    )



import random


@router.message(
    lambda m: m.text == "🎲 Основной"
)
async def run_raffle(message: Message):

    if not is_admin(message.from_user.id):
        return

    users = get_raffle_users()

    if len(users) == 0:

        await message.answer(
            "❌ Нет участников розыгрыша."
        )
        return

    bot = Bot(BOT_TOKEN)

    winners = []

    available_users = users.copy()

    winners_count = min(
        10,
        len(available_users)
    )

    for _ in range(winners_count):

        pool = []

        for user in available_users:

            pool.extend(
                [user] * user["multiplier"]
            )

        winner = random.choice(pool)

        winners.append(winner)

        available_users.remove(
            winner
        )

    text = (
        "🏆 РЕЗУЛЬТАТЫ ОСНОВНОГО РОЗЫГРЫША\n\n"
    )

    for place, winner in enumerate(
        winners,
        start=1
    ):

        prize = get_prize_by_place(
            place,
            "MAIN"
        )

        save_raffle_winner(
            place,
            winner,
            "MAIN"
        )

        username = winner["username"]

        if not username:
            username = "Без username"

        telegram_id = int(
            winner["telegram_id"]
        )

        try:

            await bot.send_message(
                telegram_id,
                f"🎉 Поздравляем!\n\n"
                f"Вы стали победителем основного розыгрыша CyberZone.\n\n"
                f"🏅 Место: {place}\n"
                f"🎁 Приз: {prize}\n\n"
                f"Для получения приза обратитесь к администратору клуба.\n\n"
                f"📍 Лачплеша 39B\n"
                f"📞 +37127210222"
            )

            notify_status = "✅"

        except Exception as e:

            print(
                "MAIN NOTIFY ERROR:",
                telegram_id,
                e
            )

            notify_status = "❌"

        text += (
            f"🏅 {place} место\n"
            f"🎁 Приз: {prize}\n"
            f"@{username}\n"
            f"ID: {telegram_id}\n"
            f"Карта: {winner['card_type']}\n"
            f"Коэффициент: x{winner['multiplier']}\n"
            f"Уведомление: {notify_status}\n\n"
        )

    text += (
        "━━━━━━━━━━━━━━\n"
        "✅ Победители сохранены в лист Winners как MAIN"
    )

    await message.answer(text)

    await bot.session.close()


@router.message(
    lambda m: m.text == "👑 VIP"
)
async def run_vip_raffle(message: Message):

    if not is_admin(message.from_user.id):
        return

    all_users = get_raffle_users()

    users = []

    for user in all_users:

        if user["card_type"] == "Gold":

            users.append(user)

    if len(users) == 0:

        await message.answer(
            "❌ Нет участников Gold."
        )
        return

    bot = Bot(BOT_TOKEN)

    winners = []

    available_users = users.copy()

    winners_count = min(
        3,
        len(available_users)
    )

    for _ in range(winners_count):

        pool = []

        for user in available_users:

            pool.extend(
                [user] * user["multiplier"]
            )

        winner = random.choice(pool)

        winners.append(winner)

        available_users.remove(
            winner
        )

    text = (
        "👑 РЕЗУЛЬТАТЫ VIP-РОЗЫГРЫША\n\n"
    )

    for place, winner in enumerate(
        winners,
        start=1
    ):

        save_raffle_winner(
            place,
            winner,
            "VIP"
        )

        username = winner["username"]

        if not username:
            username = "Без username"

        telegram_id = int(
            winner["telegram_id"]
        )

        try:

            await bot.send_message(
                telegram_id,
                f"👑 Поздравляем!\n\n"
                f"Вы стали победителем VIP-розыгрыша CyberZone.\n\n"
                f"🏅 Место: {place}\n\n"
                f"Для получения приза обратитесь к администратору клуба."
            )

            notify_status = "✅"

        except Exception as e:

            print(
                "VIP NOTIFY ERROR:",
                telegram_id,
                e
            )

            notify_status = "❌"

        text += (
            f"🏅 {place} место\n"
            f"@{username}\n"
            f"ID: {telegram_id}\n"
            f"Коэффициент: x{winner['multiplier']}\n"
            f"Уведомление: {notify_status}\n\n"
        )

    text += (
        "━━━━━━━━━━━━━━\n"
        "✅ Победители сохранены в лист Winners как VIP"
    )

    await message.answer(text)

    await bot.session.close()


@router.message(
    lambda m: m.text == "🏆 Победители"
)
async def winners_history(message: Message):

    if not is_admin(message.from_user.id):
        return

    winners = get_winners_history()

    if not winners:

        await message.answer(
            "❌ История победителей пуста.",
            reply_markup=back_keyboard
        )
        return

    text = "🏆 ИСТОРИЯ ПОБЕДИТЕЛЕЙ\n\n"

    for row in winners:

        text += (
            f"📅 {row.get('Date', '-')}\n"
            f"🏅 Место: {row.get('Place', '-')}\n"
            f"🎁 Приз: {row.get('Prize', '-')}\n"
            f"👤 {row.get('Username', '-')}\n"
            f"🆔 {row.get('Telegram_ID', '-')}\n"
            f"🎟 {row.get('Card_Type', '-')}\n"
            f"🎯 x{row.get('Multiplier', '-')}\n"
            f"🏆 {row.get('Raffle_Type', '-')}\n\n"
            f"━━━━━━━━━━━━━━\n\n"
        )

    if len(text) > 4000:
        text = text[:3900] + "\n\n..."

    await message.answer(
        text,
        reply_markup=back_keyboard
    )
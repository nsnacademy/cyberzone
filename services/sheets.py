import gspread

from google.oauth2.service_account import Credentials
from datetime import datetime

import time

from config import SPREADSHEET_ID

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]


import time
import os
import json

def get_client():

    for _ in range(3):

        try:

            creds_dict = json.loads(
                os.getenv("GOOGLE_CREDENTIALS")
            )

            creds = Credentials.from_service_account_info(
                creds_dict,
                scopes=SCOPES
            )

            return gspread.authorize(creds)

        except Exception as e:

            print(
                "GOOGLE CONNECTION ERROR:",
                e
            )

            time.sleep(2)

    raise Exception(
        "Google Sheets connection failed"
    )

def get_sheet():

    client = get_client()

    sheet = client.open_by_key(
        SPREADSHEET_ID
    )

    return sheet.worksheet("Codes")


def get_activations_sheet():

    client = get_client()

    sheet = client.open_by_key(
        SPREADSHEET_ID
    )

    return sheet.worksheet("Activations")


def get_users_sheet():

    client = get_client()

    sheet = client.open_by_key(
        SPREADSHEET_ID
    )

    return sheet.worksheet("Users")


def get_winners_sheet():

    client = get_client()

    sheet = client.open_by_key(
        SPREADSHEET_ID
    )

    return sheet.worksheet(
        "Winners"
    )


def save_user(
        telegram_id,
        username,
        card_type
):

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    for index, row in enumerate(records, start=2):

        if str(row.get("Telegram_ID")) == str(telegram_id):

            worksheet.update_cell(index, 2, username)
            worksheet.update_cell(index, 3, card_type)

            worksheet.update_cell(
                index,
                4,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )

            print("USER UPDATED")

            return

    if card_type == "Bronze":

        multiplier = 1

    elif card_type == "Silver":

        multiplier = 2

    else:

        multiplier = 5

    worksheet.append_row([
        str(telegram_id),
        username,
        card_type,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "",
        "",
        "NO",
        "",
        multiplier
    ])

    print("USER SAVED")
    print("MULTIPLIER:", multiplier)


def get_user_card_type(telegram_id):

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if str(row.get("Telegram_ID")) == str(telegram_id):

            return row.get("Card_Type")

    return None


def save_activation(
        code,
        card_type,
        telegram_id,
        username,
        package,
        prize
):

    worksheet = get_activations_sheet()

    worksheet.append_row([
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        code,
        card_type,
        telegram_id,
        username,
        package,
        prize
    ])

def get_user_by_code(code):

    worksheet = get_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if str(row.get("Code", "")).upper() == code.upper():

            return {
                "telegram_id": row.get("Telegram_ID"),
                "card_type": row.get("Card_Type")
            }

    return None


def confirm_bonus_by_code(code):

    user_data = get_user_by_code(code)

    if not user_data:
        return False

    telegram_id = str(
        user_data["telegram_id"]
    )

    card_type = str(
        user_data["card_type"]
    )

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    for index, row in enumerate(records, start=2):

        if str(row.get("Telegram_ID")) == telegram_id:

            if str(
                row.get("Bonus_Confirmed", "")
            ).upper() == "YES":

                return "ALREADY_CONFIRMED"

            if card_type == "Gold":
                multiplier = 10

            elif card_type == "Silver":
                multiplier = 4

            else:
                multiplier = 2

            worksheet.update_cell(
                index,
                7,
                "YES"
            )

            worksheet.update_cell(
                index,
                8,
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            )

            worksheet.update_cell(
                index,
                9,
                multiplier
            )

            print(
                "BONUS CONFIRMED:",
                telegram_id
            )

            return multiplier

    return False


def find_code(code):

    worksheet = get_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if row["Code"] == code:
            return row

    return None


def check_code(code):

    row = find_code(code)

    if row is None:
        return {
            "success": False,
            "message": "Код не найден"
        }

    if row["Status"] == "USED":
        return {
            "success": False,
            "message": "Код уже использован"
        }

    return {
        "success": True,
        "message": "Код действителен",
        "data": row
    }


def find_row_by_code(code):

    worksheet = get_sheet()

    codes = worksheet.col_values(1)

    for index, value in enumerate(codes, start=1):

        if value == code:
            return index

    return None


def is_admin(telegram_id):

    client = get_client()

    sheet = client.open_by_key(
        SPREADSHEET_ID
    )

    worksheet = sheet.worksheet("Admins")

    ids = worksheet.col_values(1)

    return str(telegram_id) in ids


def get_last_activations(limit=10):

    worksheet = get_activations_sheet()

    records = worksheet.get_all_records()

    records.reverse()

    return records[:limit]


def get_stats():

    worksheet = get_activations_sheet()

    records = worksheet.get_all_records()

    bronze = 0
    silver = 0
    gold = 0

    for row in records:

        card_type = row.get("Card_Type", "")

        if card_type == "Bronze":
            bronze += 1

        elif card_type == "Silver":
            silver += 1

        elif card_type == "Gold":
            gold += 1

    return {
        "total": len(records),
        "bronze": bronze,
        "silver": silver,
        "gold": gold
    }


def get_code_info(code):

    worksheet = get_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if row["Code"].upper() == code.upper():
            return row

    return None

def get_prizes():

    client = get_client()

    sheet = client.open_by_key(
        SPREADSHEET_ID
    )

    worksheet = sheet.worksheet(
        "Prizes"
    )

    return worksheet.get_all_records()


def get_wheel_used(telegram_id):

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if str(row.get("Telegram_ID")) == str(telegram_id):

            value = str(
                row.get("Wheel_Used", "")
            ).upper()

            return value == "YES"

    return False


def save_wheel_prize(
        telegram_id,
        prize
):

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    for index, row in enumerate(records, start=2):

        if str(row.get("Telegram_ID")) == str(telegram_id):

            worksheet.update_cell(
                index,
                5,
                "YES"
            )

            worksheet.update_cell(
                index,
                6,
                prize
            )

            print("WHEEL SAVED")
            print("USER:", telegram_id)
            print("PRIZE:", prize)

            return True

    return False


def get_user_prize(telegram_id):

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if str(row.get("Telegram_ID")) == str(telegram_id):

            return row.get(
                "Wheel_Prize"
            )

    return None


def get_user_info(telegram_id):

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if str(
            row.get("Telegram_ID")
        ) == str(telegram_id):

            return row

    return None


def get_multiplier(telegram_id):

    user = get_user_info(
        telegram_id
    )

    if not user:
        return 0

    try:

        return int(
            user.get(
                "Current_Multiplier",
                0
            )
        )

    except:

        return 0


def get_bonus_confirmed(telegram_id):

    user = get_user_info(
        telegram_id
    )

    if not user:
        return False

    value = str(
        user.get(
            "Bonus_Confirmed",
            ""
        )
    ).upper()

    return value == "YES"


def get_user_code(telegram_id):

    worksheet = get_sheet()

    records = worksheet.get_all_records()

    for row in records:

        if str(
            row.get("Telegram_ID", "")
        ) == str(telegram_id):

            return row.get(
                "Code",
                "-"
            )

    return "-"

def get_raffle_stats():

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    bronze = 0
    silver = 0
    gold = 0
    confirmed = 0

    for row in records:

        card = row.get("Card_Type", "")

        if card == "Bronze":
            bronze += 1

        elif card == "Silver":
            silver += 1

        elif card == "Gold":
            gold += 1

        if str(
            row.get(
                "Bonus_Confirmed",
                ""
            )
        ).upper() == "YES":

            confirmed += 1

    return {
        "total": len(records),
        "bronze": bronze,
        "silver": silver,
        "gold": gold,
        "confirmed": confirmed
    }


def activate_code(
        code,
        telegram_id,
        username
):

    print("\n========== ACTIVATE CODE ==========")
    print("CODE:", code)
    print("USER:", telegram_id)

    check = check_code(code)

    if not check["success"]:

        print("CHECK FAILED:", check)

        return check

    card_type = check["data"]["Card_Type"]

    package_name = card_type
    prize = ""

    worksheet = get_sheet()

    row_number = find_row_by_code(code)

    print("ROW NUMBER:", row_number)

    worksheet.update_cell(row_number, 3, "USED")
    worksheet.update_cell(row_number, 4, str(telegram_id))
    worksheet.update_cell(row_number, 5, username)

    worksheet.update_cell(
        row_number,
        9,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    save_activation(
        code,
        card_type,
        telegram_id,
        username,
        package_name,
        prize
    )

    save_user(
        telegram_id,
        username,
        card_type
    )

    print("ACTIVATION SUCCESS")
    print("CARD:", card_type)

    return {
        "success": True,
        "message": "Код успешно активирован",
        "card_type": card_type
    }

def get_raffle_users():

    worksheet = get_users_sheet()

    records = worksheet.get_all_records()

    users = []

    for row in records:

        print("ROW KEYS:", row)

        telegram_id = str(
            row.get("Telegram_ID", "")
        ).strip()

        username = str(
            row.get("Username")
            or row.get("Username ")
            or row.get(" Username")
            or ""
        ).strip()

        print(
            "USERNAME FOUND:",
            username
        )

        card_type = str(
            row.get("Card_Type", "")
        ).strip()

        try:

            multiplier = int(
                row.get(
                    "Current_Multiplier",
                    0
                )
            )

        except:

            multiplier = 0

        if multiplier <= 0:
            continue

        print(
            "RAFFLE USER:",
            telegram_id,
            username,
            card_type,
            multiplier
        )

        users.append({
            "telegram_id": telegram_id,
            "username": username,
            "card_type": card_type,
            "multiplier": multiplier
        })

    print(
        "RAFFLE USERS:",
        users
    )

    return users

def get_winners_history(limit=50):

    worksheet = get_winners_sheet() # type: ignore

    records = worksheet.get_all_records()

    records.reverse()

    return records[:limit]


def save_raffle_winner(
        place,
        user,
        raffle_type="MAIN"
):

    worksheet = get_winners_sheet() # type: ignore

    prize = get_prize_by_place(
        place,
        raffle_type
    )

    worksheet.append_row([
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        place,
        user["username"],
        user["telegram_id"],
        user["card_type"],
        user["multiplier"],
        raffle_type,
        prize
    ])


def get_prize_by_place(
        place,
        raffle_type
):

    client = get_client()

    sheet = client.open_by_key(
        SPREADSHEET_ID
    )

    worksheet = sheet.worksheet(
        "Raffle_Prizes"
    )

    records = worksheet.get_all_records()

    for row in records:

        if (
            str(row.get("Place")) == str(place)
            and
            str(row.get("Type")).upper() == raffle_type.upper()
        ):

            return row.get(
                "Prize",
                "TBD"
            )

    return "TBD"
import gspread
from google.oauth2.service_account import Credentials

print("ШАГ 1")

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

print("ШАГ 2")

creds = Credentials.from_service_account_file(
    "credentials.json",
    scopes=SCOPES
)

print("ШАГ 3")

client = gspread.authorize(creds)

print("ШАГ 4")

sheet = client.open("Cruncho_CyberZone_Production_Sheets_FILLED")

print("ШАГ 5")

worksheet = sheet.worksheet("Codes")

print("ШАГ 6")

print(worksheet.cell(2, 1).value)
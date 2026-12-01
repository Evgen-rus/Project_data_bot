from dotenv import load_dotenv
import os

load_dotenv()  # загружаем данные из .env


def parse_optional_int(value):
    """Превращает строку из .env в int. Пустое значение — None, без падения."""
    if value is None:
        return None
    text = str(value).strip()
    if text == "":
        return None
    return int(text)


# Telegram Bot Settings
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_CHAT_ID = parse_optional_int(os.getenv("GROUP_CHAT_ID"))

CREDENTIALS_FILE = os.getenv("CREDENTIALS_FILE")
REPORT_TIMEZONE = "Europe/Moscow"

# Формат Telegram-отчёта:
# "rich" — одна Rich Markdown-таблица на чат через sendRichMessage
# "legacy" — старый текст через sendMessage (откат)
# Допустимые значения: legacy | rich
REPORTS_MESSAGE_FORMAT = "rich"

SECONDARY_SHEET = {
    'SPREADSHEET_ID': os.getenv("SECONDARY_SPREADSHEET_ID"),
    'NAME': "[учет данных] 2025",
    'RANGE': '1:227',  # Новые даты добавляются справа.
    'PROJECT_COLUMN': 'A',
    'STATUS_COLUMN': 'B',
    'VOLUME_COLUMN': 'C',
    'REMAINING_COLUMN': 'E',
    'TOTAL_ISSUED_COLUMN': 'F',
}

MESSAGES = {
    'SECONDARY_REPORT': r"""🔍 \[LR конкуренты] Ежедневный отчет поступления данных за {date}:

{projects_data}""",

    'SECONDARY_PROJECT_FORMAT': """
Проект: *{name}*
Тариф: {total_issued}/{total_volume}
Выдано за сегодня: {today_data}
Остаток: {tariff_remaining}
""",

    'PROJECTS_TO_DISABLE': """
🚨 *ВНИМАНИЕ! Тарифы исчерпаны:*

{projects_list}

*Необходимо отключить указанные проекты!*
""",

    'PROJECTS_TO_REDUCE': """
⚠️ *ВНИМАНИЕ! Остаток меньше чем на день:*

{projects_list}

*Необходимо уменьшить лимиты для указанных проектов!*
"""
}


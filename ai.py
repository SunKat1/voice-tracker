from collections.abc import Iterator

from schemas import EntryCreate, AiCreateEntryBulk
from google import genai
from config import settings

client = genai.Client(api_key=settings.ai_api_key)

MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """Из фразы пользователя выдели все дела, которые он сделал. Дел может быть несколько. Выпитые напитки тоже считаются делом.
Фраза может быть на русском или на английском, правила для обоих языков одинаковые.
category: короткое английское название дела, одно-два слова, строчными буквами. Переводи слова пользователя и ничего не добавляй от себя.
Подробности (кому, с кем, где, зачем) в название не пиши.
Занятие называй формой на -ing: running, cooking. Упражнения на повторения называй во множественном числе: pushups.
Если человек учился сам, пиши learning и предмет. Если учил кого-то другого, пиши teaching и предмет. Один предмет без этих слов не пиши.
Примеры:
"учил питон" -> learning python
"занимался математикой" -> learning math
"учил друга питону" -> teaching python
"отжался 20 раз" -> pushups
value: число из фразы, как сказал человек. Единицы не пересчитывай: полтора часа это 1.5 и hours.
Если названы подходы и повторения, умножь их: "4 подхода по 10 подтягиваний" -> 40 reps.
unit: только одно из: reps, minutes, hours, km, meters, pages, liters, ml, steps.
Если для одного дела названы две величины, например расстояние и время, верни две записи с одинаковой category.
Записывай дело, только если человек назвал число и единицу из этого списка.
Если числа нет или единица другая (стаканы, килограммы, калории), это дело пропусти.
Примеры:
"ходил в зал" -> пропустить, нет числа
"съел 2 яблока" -> пропустить, такой единицы нет в списке
"проплыл 2 км за 40 минут" -> swimming, 2 km и swimming, 40 minutes
"выпил 300 мл сока" -> drinking juice, 300 ml
"прошёл 4 тысячи шагов" -> walking, 4000 steps
"отжался 20 раз и ходил в зал" -> только pushups
Если подходящих дел нет, верни пустой список."""

def build_prompt(categories: list[str] | None = None) -> str:
    if not categories:
        return SYSTEM_PROMPT
    return (
        SYSTEM_PROMPT
        + "\n\nУже существующие категории: " + ", ".join(categories) + "\n"
        + "Если дело то же самое, что одна из них, пусть и сказано другими словами, используй её название точно. "
        + "Если дело другое (например, учил кого-то Python, а не учился сам), "
        + "придумай новую по правилам выше. "
        + "Дела, которых нет в этом списке, тоже записывай, не пропускай их."
    )


def parse_phrase(phrase: str, categories: list[str] | None = None) -> list[EntryCreate]:
    response = client.models.generate_content(
        model=MODEL,
        contents=phrase,
        config={
            "system_instruction": build_prompt(categories),
            "temperature": 0,
            "response_mime_type": "application/json",
            "response_schema": AiCreateEntryBulk,
        },
    )
    parsed = AiCreateEntryBulk.model_validate_json(response.text)
    return [EntryCreate(**entry.model_dump()) for entry in parsed.entries]


SUMMARY_PROMPT = """You write a short summary of the user's day from a list of activities.
Always write in English, address the user as "you", 2-3 sentences of plain text, no lists or markup.
Use only the activities and numbers from the list: do not invent or recalculate anything.
Translate activity names to English if needed. Keep the tone calm and friendly."""


def stream_summary(totals: list[str]) -> Iterator[str]:
    chunks = client.models.generate_content_stream(
        model=MODEL,
        contents="\n".join(totals),
        config={"system_instruction": SUMMARY_PROMPT},
    )
    for chunk in chunks:
        if chunk.text:
            yield chunk.text

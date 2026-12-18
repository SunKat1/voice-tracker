from schemas import EntryCreate, AiCreateEntryBulk
from google import genai
from config import settings

client = genai.Client(api_key=settings.ai_api_key)

SYSTEM_PROMPT = """Из фразы пользователя выдели все дела, которые он сделал. Дел может быть несколько.
category: короткое английское название дела, строчными буквами. Переводи слова пользователя и ничего не добавляй от себя.
Примеры:
"учил питон" -> learning python
"отжался 20 раз" -> pushups
value: число повторений или длительность, как сказал человек. Единицы не пересчитывай: полтора часа это 1.5 и hours.
unit: только одно из: reps, minutes, hours.
Записывай дело, только если человек назвал число и единицу из этого списка.
Если числа нет или единица другая (километры, кружки, страницы), это дело пропусти.
Примеры:
"ходил в зал" -> пропустить, нет числа
"пробежал 5 км" -> пропустить, километров нет в списке
"отжался 20 раз и ходил в зал" -> только pushups
Если подходящих дел нет, верни пустой список."""


def parse_phrase(phrase: str) -> list[EntryCreate]:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=phrase,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "response_mime_type": "application/json",
            "response_schema": AiCreateEntryBulk,
        },
    )
    parsed = AiCreateEntryBulk.model_validate_json(response.text)
    return [EntryCreate(**entry.model_dump()) for entry in parsed.entries]
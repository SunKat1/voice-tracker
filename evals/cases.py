CASES = [
    {
        "phrase": "сделал 20 отжиманий",
        "expected": [{"category": "pushups", "value": 20, "unit": "reps"}],
    },
    {
        "phrase": "20 раз отжался",
        "expected": [{"category": "pushups", "value": 20, "unit": "reps"}],
    },
    {
        "phrase": "20 раз отжался и учил Пайтон пол часа",
        "expected": [{"category": "pushups", "value": 20, "unit": "reps"}, {"category": "learning python", "value": 0.5, "unit": "hours"}],
    },
    {
        "phrase": "медитировал полтора часа и десять раз отжался",
        "expected": [{"category": "meditating", "value": 1.5, "unit": "hours"}, {"category": "pushups", "value": 10, "unit": "reps"}],
    },
    {
        "phrase": "Привет как дела?",
        "expected": [],
    },
    {
        "phrase": "ходил в зал",
        "expected": [],
    },
    {
        "phrase": "я тут короче побегал примерно пол часа",
        "expected": [{"category": "running", "value": 0.5, "unit": "hours"}],
    },
    {
        "phrase": "пробежал пять километров",
        "expected": [],
    },
    {
        "phrase": "двадцать пять приседаний",
        "expected": [{"category": "squats", "value": 25, "unit": "reps"}]
    },
    {
        "phrase": "час занимался английским",
        "expected": [{"category": "learning english", "value": 1, "unit": "hours"}]
    },
    {
        "phrase": "бегал минут двадцать",
        "expected": [{"category": "running", "value": 20, "unit": "minutes"}]
    },

    # обычные единицы
    {
        "phrase": "читал 45 минут",
        "expected": [{"category": "reading", "value": 45, "unit": "minutes"}]
    },
    {
        "phrase": "учил питон 1.5 часа",
        "expected": [{"category": "learning python", "value": 1.5, "unit": "hours"}]
    },
    {
        "phrase": "сделал 3 подхода по 20 отжиманий",
        "expected": [{"category": "pushups", "value": 60, "unit": "reps"}]
    },
    {
        "phrase": "пробежал 10 км за час",
        "expected": [{"category": "running", "value": 1, "unit": "hours"}]
    },

    # три дела в одной фразе
    {
        "phrase": "медитировал 10 минут, отжался 15 раз и читал час",
        "expected": [
             {"category": "meditating", "value": 10, "unit": "minutes"},
             {"category": "pushups", "value": 15, "unit": "reps"},
             {"category": "reading", "value": 1, "unit": "hours"},
        ]
    },

    # английский язык
    {
        "phrase": "today I did 20 pushups",
        "expected": [{"category": "pushups", "value": 20, "unit": "reps"}]
    },

    # не сделано: планы и отказ
    {
        "phrase": "завтра пойду в зал на два часа",
        "expected": []
    },
    {
        "phrase": "хотел отжаться 50 раз, но не стал",
        "expected": []
    },
    {
        "phrase": "сегодня ничего не делал",
        "expected": []
    },

    # нет точного числа или чужая единица
    {
        "phrase": "сделал пару подходов",
        "expected": []
    },
    {
        "phrase": "выпил 2 литра воды",
        "expected": []
    },
    {
        "phrase": "прочитал 30 страниц",
        "expected": []
    },

    # то же дело другими словами: берём существующую категорию
    {
        "phrase": "час сидел над питоном",
        "categories": ["learning python", "pushups", "reading"],
        "expected": [{"category": "learning python", "value": 1, "unit": "hours"}]
    },
    {
        "phrase": "вышел на пробежку на 25 минут",
        "categories": ["learning python", "running"],
        "expected": [{"category": "running", "value": 25, "unit": "minutes"}]
    },
    {
        "phrase": "полчаса сидел с книжкой",
        "categories": ["reading", "running"],
        "expected": [{"category": "reading", "value": 0.5, "unit": "hours"}]
    },

    # похожее, но другое дело: нужна новая категория
    {
        "phrase": "полчаса объяснял другу питон",
        "categories": ["learning python", "pushups"],
        "expected": [{"category": "teaching python", "value": 0.5, "unit": "hours"}]
    },
    {
        "phrase": "сделал 15 приседаний",
        "categories": ["pushups", "running"],
        "expected": [{"category": "squats", "value": 15, "unit": "reps"}]
    },

    # новое название короткое, без подробностей
    {
        "phrase": "40 минут учил младшую сестру английскому у бабушки на кухне",
        "expected": [{"category": "teaching english", "value": 40, "unit": "minutes"}]
    },

    # существующая и новая категория в одной фразе
    {
        "phrase": "20 минут побегал в парке и час готовил ужин",
        "categories": ["running", "reading"],
        "expected": [
            {"category": "running", "value": 20, "unit": "minutes"},
            {"category": "cooking", "value": 1, "unit": "hours"},
        ]
    },
]
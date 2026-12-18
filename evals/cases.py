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
        "expected": [{"category": "meditation", "value": 1.5, "unit": "hours"}, {"category": "pushups", "value": 10, "unit": "reps"}],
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
             {"category": "meditation", "value": 10, "unit": "minutes"},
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
]
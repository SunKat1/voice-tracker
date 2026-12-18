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
]
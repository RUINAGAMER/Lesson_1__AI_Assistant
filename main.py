# Урок 1. Мій перший асистент у консолі
import json
import os
import random
import time
from datetime import datetime

NAME = "АІДА"
DELAY = 0.02
USER_FILE = "user.json"
NOTES_FILE = "notes.txt"

TOPICS = {
    "exit": ["вихід", "стоп", "бувай"],
    "help": ["допомога", "help", "що вмієш"],
    "add_note": ["запиши", "запам'ятай"],
    "read_notes": ["прочитай мої нотатки", "мої нотатки"],
    "clear_notes": ["очисти нотатки"],
    "my_name": ["як мене звати", "моє ім'я"],
    "favorite": ["моя улюблена тема"],
    "greeting": ["привіт", "вітаю", "добрий день"],
    "time": ["котра година", "скільки часу"],
    "joke": ["жарт", "анекдот", "пожартуй"],
}

GREETINGS = {
    "бадьорий": ["Привіт, {name}! Починаємо?", "Вітаю, {name}!"],
    "спокійний": ["Привіт, {name}. Я слухаю.", "Добрий день, {name}."],
    "веселий": ["Хей-хей, {name}!", "Привіт, {name}! Анекдот?"],
}

JOKES = [
    "Баг — це не помилка, а фішка!",
    "Чому програмісти люблять темну тему? Світло притягує баги!",
]

# QUOTES = [
#     "Помилка - це не провал, а підказка.",
#     "Маленький крок щодня - це вже рух уперед.",
# ]
#
# WEATHER = ["Сонячно, +22", "Хмарно, +16", "Дощ, +12"]

MOOD = random.choice(list(GREETINGS))
USER = {}

def say(text):
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()

# -------------------------- пам'ять: профіль користувача (user.json)
def load_user():
    if not os.path.exists(USER_FILE):
        return None
    try:
        with open(USER_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None

def save_user():
    with open(USER_FILE, "w", encoding="utf-8") as f:
        json.dump(USER, f, ensure_ascii=False, indent=2)

def first_meeting():
    say("Привіт! Ми ще не знайомі. Як тебе звати?")
    name = input("Ти: ").strip() or "друже"
    USER.update({
        "name": name,
        "favorite": None,
        "visits": 1
    })
    save_user()
    say(f"Приємно познайомитись, {name}! Я запам'ятаю.")

def do_add_note(user_text):
    parts = user_text.split(maxsplit=1)
    if len(parts) < 2:
        return "Що записати? Напиши: запиши купити хліб"
    stamp = datetime.now().strftime("%d.%m %H.%M")
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"{stamp} - {parts[1]}\n")
    return "Готово, нотатку збережено"

def do_read_notes(user_text):
    if not os.path.exists(NOTES_FILE):
        return "нотатки поки немає"
    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        lines = f.read().strip().splitlines()
    numbered = [f"{i}. {ln}" for i, ln in enumerate(lines, 1)]
    return "Твої нотатки: \n" + "\n".join(numbered)

def do_clear_notes(user_text):
    if os.path.exists(NOTES_FILE):
        os.remove(NOTES_FILE)
    return "Нотатки видалено"

def do_greeting(user_text):
    return random.choice(GREETINGS[MOOD]).format(name=USER["name"])

def do_my_name(user_text):
    return f"Тебе звати {USER['name']}"

def do_favorite(user_text):
    topic = user_text.lower().split("тема", 1)[1].strip(" —-:")
    if not topic:
        return "Напиши: моя улюблена тема — космос"
    USER["favorite"] = topic
    save_user()
    return f"Запам'ятовую: тобі подобається {topic}."

def do_time(user_text):
    return "Зараз " + datetime.now().strftime("%H:%M")

def do_joke(user_text):
    return random.choice(JOKES)

# def do_quote():
#     return random.choice(QUOTES)
#
# def do_weather():
#     return "Навчальний прогноз: " + random.choice(WEATHER)

def do_help(user_text):
    return "Вмію: привіт, час, жарт, запиши ..., мої нотатки, вихід."

ACTIONS = {
    "greeting": do_greeting,
    "time": do_time,
    "joke": do_joke,
    "help": do_help,
    "add_note": do_add_note,
    "read_notes": do_read_notes,
    "clear_notes": do_clear_notes,
    "my_name": do_my_name,
    "favorite": do_favorite,
}

def analyze(user_text):
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"


def main():
    loaded = load_user()
    if loaded is None:
        first_meeting()
    else:
        USER.update(loaded)
        USER["visits"] = USER.get("visits", 0) + 1
        save_user()
        say(f"З поверненням, {USER['name']}! Візит №{USER['visits']}.")
        if USER.get("favorite"):
            say(f"Пам'ятаю, тобі подобається {USER['favorite']}.")
    say("Напиши <<допомога>>, щоб побачити команди.")

    while True:
        user_text = input("Ти: ")
        topic = analyze(user_text)
        if topic == "exit":
            say("До зустрічі!")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action(user_text))
        else:
            say("Цього я ще не вмію. Напиши <<допомога>>.")

if __name__ == "__main__":
    main()
 

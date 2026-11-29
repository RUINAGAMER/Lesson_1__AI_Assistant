# Урок 1. Мій перший асистент у консолі
import random
import time
from datetime import datetime

NAME = "Aida"
DELAY = 0.02

TOPICS = {
    "exit": ["вихід", "стоп", "бувай"],
    "help": ["допомога", "help", "що вмієш"],
    "greetings": ["привіт", "вітаю", "добрий день"],
    "time": ["котра година", "скільки часу", "час"],
    "jokes": ["жарт", "анекдот", "пожартуй"],
    "quote": ["цитата", "мудрість", "порада"],
    "weather": ["погода", "дощ", "сонце"],
}

GREETINGS = {
    "бадьорий": ["Привіт! Починаємо?", "Вітаю! Вперед до справ!"],
    "спокійний": ["Привіт. Я слухаю", "Добрий день."],
    "веселий" : ["Хей-хей! Привіт!", "Привіт! Анекдот?"],
}

JOKES = [
    "Баг — це не помилка, а фішка!",
    "Чому програмісти люблять темну тему? Світло притягує баги!",
]

QUOTES = [
    "Помилка - це не провал, а підказка.",
    "Маленький крок щодня -  це вже рух вперед.",
]

WEATHER = ["Сонячно, +22", "Хмарно, +16", "Дощ, +12"]

MOOD = random.choice(list(GREETINGS))

def say(text):
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()

def analyze(user_text):
    text = user_text.lower()
    for topic, words in  TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"

def do_greeting():
    return random.choice(GREETINGS[MOOD])

def do_time():
    return "зараз " + datetime.now().strftime("%H:%M")

def do_joke():
    return random.choice(JOKES)

def do_quote():
    return random.choice(QUOTES)

def do_weather():
    return "Навчвльний прогноз: " + random.choice(WEATHER)

def do_help():
    return "Вмію: привіт, час, жарт, цитата, погода, вихід."

ACTIONS = {
    "greetings": do_greeting,
    "time": do_time,
    "jokes": do_joke,
    "quote": do_quote,
    "weather": do_weather,
    "help": do_help,
}

def main():
    say(f"Привіт! Я -{NAME}, настрій дня {MOOD}.")
    say("Напиши <<допомога>>, щоб побачити командию.")
    while True:
        user_text = input("Ти : ")
        topic = analyze(user_text)
        if topic == "exit":
            break
        action = ACTIONS.get(topic)
        if action:
            say(action())
        else:
            say("Цього я ще не вмію. Напиши <<допомога>>.")

if __name__ == "__main__":
    main()


#Кінець Програмипрти

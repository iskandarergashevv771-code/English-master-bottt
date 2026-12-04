


  
import telebot
from telebot import types
import database as db

TOKEN = "8373859117:AAGlWcSXw0U-SZXqKRMCkaHhLzQjjfWNzTM"
bot = telebot.TeleBot(TOKEN)

# ================= VOCABULARY =================

words = [
    ("Achieve", "Erishmoq"),
    ("Improve", "Yaxshilamoq"),
    ("Believe", "Ishonmoq"),
    ("Opportunity", "Imkoniyat"),
    ("Experience", "Tajriba"),
    ("Knowledge", "Bilim"),
    ("Develop", "Rivojlantirmoq"),
    ("Environment", "Atrof-muhit"),
    ("Successful", "Muvaffaqiyatli"),
    ("Decision", "Qaror"),
    ("Challenge", "Qiyinchilik"),
    ("Confident", "O'ziga ishongan"),
    ("Relationship", "Munosabat"),
    ("Recommend", "Tavsiya qilmoq"),
    ("Responsible", "Mas'uliyatli")
]

# ================= GRAMMAR =================

grammar = {
    "Present Simple": "I play football every day.\nShe works at a school.\n\nPresent Simple odatiy ish-harakatlar uchun ishlatiladi.",
    "Past Simple": "I watched a movie yesterday.\nShe visited London last year.\n\nPast Simple o'tgan zamondagi ishlar uchun ishlatiladi.",
    "Present Perfect": "I have finished my homework.\nShe has visited Paris.\n\nPresent Perfect o'tmishda boshlangan yoki natijasi hozirga bog'liq ishlar uchun ishlatiladi.",
    "Future Simple": "I will study tomorrow.\nHe will come soon.\n\nFuture Simple kelajakdagi ishlar uchun ishlatiladi.",
    "Modal Verbs": "You should study more.\nI might visit him.\n\nShould maslahat, might ehtimollik bildiradi.",
    "First Conditional": "If I study hard, I will pass the exam.\n\nFirst Conditional kelajakdagi real ehtimoliy vaziyatlar uchun ishlatiladi."
}

# ================= TESTS =================

questions = [
    {
        "q": "She ___ to school every day.",
        "options": ["go", "goes", "going"],
        "answer": "goes"
    },
    {
        "q": "I ___ my homework yesterday.",
        "options": ["do", "did", "done"],
        "answer": "did"
    },
    {
        "q": "They have ___ their work.",
        "options": ["finish", "finishing", "finished"],
        "answer": "finished"
    },
    {
        "q": "If it rains, I ___ at home.",
        "options": ["will stay", "stayed", "staying"],
        "answer": "will stay"
    },
    {
        "q": "You ___ respect your parents.",
        "options": ["should", "might", "was"],
        "answer": "should"
    }
]

# ================= SPEAKING =================

speaking_questions = [
    "Tell me about your hobbies.",
    "What do you usually do in your free time?",
    "Describe your favourite game.",
    "What is your dream job?",
    "Why are you learning English?",
    "Describe your best friend.",
    "What did you do yesterday?",
    "Which country would you like to visit?",
    "Do you prefer studying alone or with friends?",
    "What are your plans for the future?"
]

# ================= USER STATES =================

user_states = {}
user_data = {}

# ================= MAIN MENU =================

def main_menu():
    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    markup.row("📚 Vocabulary", "📖 Grammar")
    markup.row("📝 Tests", "🎤 Speaking")
    markup.row("📊 My Progress")

    return markup


@bot.message_handler(commands=["start"])
def start(message):
    uid = message.from_user.id
    username = message.from_user.username or "User"

    db.add_user(uid, username)

    bot.send_message(
        uid,
        "Welcome to English Master!\n\n"
        "Ingliz tilini birgalikda o'rganamiz!",
        reply_markup=main_menu()
    )


# ================= VOCABULARY =================

@bot.message_handler(func=lambda m: m.text == "📚 Vocabulary")
def vocabulary(message):
    user_data[message.from_user.id] = {"word_index": 0}
    show_word(message.from_user.id)


def show_word(uid):
    index = user_data[uid]["word_index"]

    if index >= len(words):
        bot.send_message(
            uid,
            "🎉 Barcha yangi so'zlarni o'rganding!",
            reply_markup=main_menu()
        )
        return

    english, uzbek = words[index]
    db.add_word(uid)

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("➡️ Next word")
    markup.row("🏠 Main menu")

    bot.send_message(
        uid,
        f"📚 Word {index + 1}/{len(words)}\n\n"
        f"🇬🇧 {english}\n"
        f"🇺🇿 {uzbek}",
        reply_markup=markup
    )


@bot.message_handler(func=lambda m: m.text == "➡️ Next word")
def next_word(message):
    uid = message.from_user.id

    if uid not in user_data:
        user_data[uid] = {"word_index": 0}

    user_data[uid]["word_index"] += 1
    show_word(uid)


# ================= GRAMMAR =================

@bot.message_handler(func=lambda m: m.text == "📖 Grammar")
def grammar_menu(message):
    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    for topic in grammar:
        markup.add(topic)

    markup.add("🏠 Main menu")

    bot.send_message(
        message.chat.id,
        "📖 Grammar mavzusini tanlang:",
        reply_markup=markup
    )


@bot.message_handler(func=lambda m: m.text in grammar)
def grammar_detail(message):
    bot.send_message(
        message.chat.id,
        grammar[message.text],
        reply_markup=main_menu()
    )


# ================= TESTS =================

@bot.message_handler(func=lambda m: m.text == "📝 Tests")
def start_test(message):
    uid = message.from_user.id

    user_states[uid] = "test"
    user_data[uid] = {
        "question_index": 0,
        "score": 0
    }

    send_question(uid)


def send_question(uid):
    index = user_data[uid]["question_index"]

    if index >= len(questions):
        score = user_data[uid]["score"]

        bot.send_message(
            uid,
            f"🏁 Test tugadi!\n\n"
            f"Natija: {score}/{len(questions)}\n"
            f"To'g'ri javoblar: {score}\n\n"
            f"Har bir to'g'ri javob uchun +10 XP!",
            reply_markup=main_menu()
        )

        user_states.pop(uid, None)
        user_data.pop(uid, None)
        return

    question = questions[index]

    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    for option in question["options"]:
        markup.add(option)

    markup.add("🏠 Main menu")

    bot.send_message(
        uid,
        f"📝 Question {index + 1}/{len(questions)}\n\n"
        f"{question['q']}",
        reply_markup=markup
    )


# ================= SPEAKING =================

@bot.message_handler(func=lambda m: m.text == "🎤 Speaking")
def start_speaking(message):
    uid = message.from_user.id

    user_states[uid] = "speaking"
    user_data[uid] = {
        "speaking_index": 0
    }

    send_speaking_question(uid)


def send_speaking_question(uid):
    index = user_data[uid]["speaking_index"]

    if index >= len(speaking_questions):
        bot.send_message(
            uid,
            "🎉 Speaking savollari tugadi!\n"
            "Ajoyib! Barcha savollarga javob berding.",
            reply_markup=main_menu()
        )

        user_states.pop(uid, None)
        user_data.pop(uid, None)
        return

    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    markup.add("🏠 Main menu")

    bot.send_message(
        uid,
        f"🎤 Speaking {index + 1}/{len(speaking_questions)}\n\n"
        f"{speaking_questions[index]}\n\n"
        "Javobingni ingliz tilida yoz:",
        reply_markup=markup
    )


# ================= MESSAGE HANDLER =================

@bot.message_handler(func=lambda m: True)
def handle_message(message):
    uid = message.from_user.id
    text = message.text

    if text == "🏠 Main menu":
        user_states.pop(uid, None)
        user_data.pop(uid, None)

        bot.send_message(
            uid,
            "🏠 Main menu",
            reply_markup=main_menu()
        )
        return

    # TEST ANSWERS
    if user_states.get(uid) == "test":
        index = user_data[uid]["question_index"]
        correct = questions[index]["answer"]

        if text == correct:
            user_data[uid]["score"] += 1
            db.add_correct(uid)

            bot.send_message(uid, "✅ Correct! +10 XP")
        else:
            bot.send_message(
                uid,
                f"❌ Incorrect!\n"
                f"Correct answer: {correct}"
            )

        user_data[uid]["question_index"] += 1
        send_question(uid)
        return

    # SPEAKING ANSWERS
    if user_states.get(uid) == "speaking":
        if not text or not text.strip():
            bot.send_message(uid, "Iltimos, javob yoz.")
            return

        db.add_speaking(uid)

        user_data[uid]["speaking_index"] += 1

        bot.send_message(
            uid,
            "✅ Javobing qabul qilindi!\n"
            "⭐ +5 XP"
        )

        send_speaking_question(uid)
        return

    # PROGRESS
    if text == "📊 My Progress":
        data = db.get_user(uid)

        if data:
            xp = data[5]

            if xp >= 200:
                level = "Intermediate"
            elif xp >= 100:
                level = "Pre-Intermediate"
            elif xp >= 50:
                level = "Elementary"
            else:
                level = "Beginner"

            bot.send_message(
                uid,
                f"📊 MY PROGRESS\n\n"
                f"⭐ XP: {xp}\n"
                f"🏆 Level: {level}\n"
                f"📚 Words learned: {data[2]}\n"
                f"✅ Correct answers: {data[3]}\n"
                f"🎤 Speaking answers: {data[4]}",
                reply_markup=main_menu()
            )
        return


print("ENGLISH MASTER BOT IS RUNNING!")
bot.infinity_polling()

import os
import logging
import telebot
from google import genai
from google.genai import types # 1. Добавили импорт типов
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

bot = telebot.TeleBot(TOKEN)
client = genai.Client(api_key=GEMINI_KEY)

logging.basicConfig(
    filename='bot.log',
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding='utf-8'
)

# Приветствие по команде /start
@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.send_message(message.chat.id, "Привет! Задай мне любой вопрос, и я отвечу.")

# Ответы на любые текстовые сообщения через ИИ
@bot.message_handler(content_types=['text'])
def handle_ai(message):
    try:
        otvet = client.models.generate_content(
            model="gemini-3.6-flash", # 2. Исправили название модели
            contents=message.text,
            config=types.GenerateContentConfig( # 3. Исправили заглавную G
                system_instruction="Всегда отвечай строго на русском языке"
            )
        )
        bot.send_message(message.chat.id, otvet.text)
    except Exception as e:
        logging.error(f"Ошибка: {e}")
        bot.send_message(message.chat.id, "Произошла ошибка, обратитесь к разработчику")

bot.polling(none_stop=True)
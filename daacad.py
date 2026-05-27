import os
import telebot
import google.generativeai as genai

# 1. Ku xir aqoonsiga Gemini AI API Key
# Waxaan ka soo qaadeynaa Environment Variables ee Render
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

# 2. Ku xir Token-ka Bot-kaaga Telegram
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# Habaynta qaabka Gemini u jawaabayo
model = genai.GenerativeModel('gemini-pro')

# Marka qofku uu bishilo /start ama /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Kala soco Dacad Bot! Ku soo dhowaw, wax kasta ii soo qor aan kuu jawaabee.")
# Marka qofku uu qoraal caadi ah u soo diro bot-ka
@bot.message_handler(func=lambda message: True)
def chat_with_gemini(message):
    try:
        # U dir qoraalka qofka dhanka Gemini AI
        response = model.generate_content(message.text)
        
        # Jawaabta Gemini u soo celi qofka Telegram-ka jooga
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, "Waan ka raalliyahay, hadda xoogaa culeys ah ayaa jira. Isku day mar kale.")

# Kici bot-ka si uu u shaqeeyo joogto ah
if __name__ == "__main__":
    print("Bot-kii waa uu kacay oo waa diyaar...")
    bot.infinity_polling()


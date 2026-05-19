import telebot

TOKEN = '8874895461:AAGt_ZMXAbdaqAliNa-Cpj3-KvxbHYyKhQQ'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def welcome_message(message):

    text = message.text.lower()

    if "سعر" in text or "اسعار" in text:
        bot.reply_to(
            message,
            "هلا بك 🌟\nأسعار خدماتنا تبدأ من 50 ريال.\nإذا حاب تكمل الطلب اكتب: نعم"
        )

    elif "نعم" in text:
        bot.reply_to(
            message,
            "✅ تم تنفيذ طلبك بنجاح!\nللمزيد من المعلومات تواصل معنا على الرقم:\n99112244"
        )

    elif "لا" in text:
        bot.reply_to(
            message,
            "🙏 شكراً لتواصلك معنا!"
        )

    else:
        bot.reply_to(
            message,
            "👋 أهلاً بك في خدمة SH التقنية\nكيف أقدر أخدمك اليوم؟"
        )

print("Ready to receive messages...")

bot.polling()
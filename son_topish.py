import telebot
import random

TOKEN = "token ochirilgan"

bot = telebot.TeleBot(TOKEN)

son = 0
urinish = 0


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id,
                     "Salom! Son topish o'yiniga xush kelibsiz. /oyin buyrug'ini yuboring.")


@bot.message_handler(commands=["oyin"])
def oyin(message):
    global son, urinish

    son = random.randint(1, 20)
    urinish = 0

    bot.send_message(message.chat.id,
                     "Men 1 dan 20 gacha son o'yladim. Topib ko'ring!")


@bot.message_handler(func=lambda message: True)
def tekshir(message):
    global urinish

    try:
        raqam = int(message.text)
        urinish = urinish + 1

        if raqam < son:
            bot.send_message(message.chat.id, "Men o'ylagan son siz yuborgan sondan kotta!")
        elif raqam > son:
            bot.send_message(message.chat.id, "Men o'ylagan son siz yuborgan sondan kichik!")
        else:
            bot.send_message(message.chat.id,
                             "Barakalla! Siz topdingiz! 🎉")
            bot.send_message(message.chat.id,
                             "Urinishlar soni: " + str(urinish))

    except:
        bot.send_message(message.chat.id, "Iltimos, raqam kiriting!")


print("Bot ishga tushdi")
bot.infinity_polling()

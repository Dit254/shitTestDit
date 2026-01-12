import telebot
import time as t

bot=telebot.TeleBot("8265814157:AAHE7JE09vt76IEumUiPTsjCJ1xsuIfJY2c")
user_id = 1585547938

@bot.message_handler(content_types=['text'])
def main(message):
    m = message
    print(m.from_user.id)
    bot.send_message(user_id, "иди нахуй")

# if __name__ == "__main__": bot.infinity_polling()
# bot.send_message(user_id, "прошёл")

def main2(user_id):
    bot.send_message(user_id, "прошёл")
    while True:
        t.sleep(1*60)
        bot.send_message(user_id, "прошёл")

if __name__ == "__main__": main2(user_id)
from telegram.ext import Updater, CommandHandler
import time, threading, os

TOKEN = os.getenv("TOKEN")

def countdown(update, context):
    try:
        seconds = int(context.args[0])
        message = ' '.join(context.args[1:]) if len(context.args) > 1 else "⏳ Countdown started!"
        chat_id = update.effective_chat.id

        context.bot.send_message(chat_id=chat_id, text=f"{message}\nTime remaining: {seconds} seconds")

        def run_countdown():
            checkpoints = [600, 300, 60, 30, 10, 5, 1]
            for remaining in range(seconds, 0, -1):
                if remaining in checkpoints:
                    context.bot.send_message(chat_id=chat_id, text=f"⏳ {remaining} seconds left!")
                time.sleep(1)
            context.bot.send_message(chat_id=chat_id, text="🚀 Time's up!")

        threading.Thread(target=run_countdown).start()

    except (IndexError, ValueError):
        update.message.reply_text("Usage: /countdown <seconds> <message>")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("countdown", countdown))
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()

import os
os.system("pip install python-telegram-bot")

from telegram.ext import *

app = Application.builder().token("9048662977:AAGIDR1iCpEz0C9dVE8Qu1x8GOfCY03h82c").build()

async def hello(update, context):
    await update.message.reply_text("سلام")

app.add_handler(CommandHandler("start", hello))
app.add_handler(MessageHandler(filters.TEXT, hello))

app.run_polling()
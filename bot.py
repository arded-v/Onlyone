from telegram.ext import *

app = Application.builder().token("BOT_TOKEN").build()

async def hello(update, context):
    await update.message.reply_text("سلام")

app.add_handler(CommandHandler("start", hello))
app.add_handler(MessageHandler(filters.TEXT, hello))

app.run_polling()

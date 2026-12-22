import os
os.system("pip install python-telegram-bot")

from telegram.ext import *

app = Application.builder().token("9048662977:AAGIDR1iCpEz0C9dVE8Qu1x8GOfCY03h82c").build()

async def start(update, context):
    await update.message.reply_text("سلام، برای شروع یک ویدئو بفرست.")

async def video(update, context):
    context.user_data["video"] = update.message.video or update.message.document
    await update.message.reply_text("لطفا متن توضیحات جدید را وارد کنید‌.")

async def caption(update, context):
    if "video" not in context.user_data:
        return

    await update.message.reply_text("در حال ارسال...")
    await context.bot.copy_message(
        chat_id=update.effective_chat.id,
        from_chat_id=update.effective_chat.id,
        message_id=context.user_data["video"].message_id,
        caption=update.message.text
    )
    del context.user_data["video"]

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.VIDEO | filters.Document.VIDEO, video))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, caption))

app.run_polling()
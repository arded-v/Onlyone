
import os
os.system("pip install python-telegram-bot")

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters
)

TOKEN = "9048662977:AAGIDR1iCpEz0C9dVE8Qu1x8GOfCY03h82c"
CHANNEL_ID = "-1006075081744"
app = Application.builder().token(TOKEN).build()


async def start(update, context):
    await update.message.reply_text(
        "سلام! عکس، ویدئو، موسیقی یا فایل بفرست."
    )


async def receive(update, context):
    context.user_data["message_id"] = update.message.message_id

    await update.message.reply_text(
        "لطفاً کپشن یا متن جدید را وارد کن."
    )


async def publish(update, context):
    if "message_id" not in context.user_data:
        return

    message_id = context.user_data["message_id"]

    try:
        await context.bot.copy_message(
            chat_id=CHANNEL_ID,
            from_chat_id=update.effective_chat.id,
            message_id=message_id,
            caption=update.message.text
        )

        await update.message.reply_text(
            "با موفقیت در کانال منتشر شد. ✅"
        )

        del context.user_data["message_id"]

    except Exception as e:
        await update.message.reply_text(
            f"خطا در انتشار: {e}"
        )


app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(
        filters.PHOTO |
        filters.VIDEO |
        filters.Document.ALL |
        filters.AUDIO |
        filters.VOICE |
        filters.ANIMATION,
        receive
    )
)

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        publish
    )
)

app.run_polling()

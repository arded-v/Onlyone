
import os
os.system("pip install python-telegram-bot")

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters
)

TOKEN = "9048662977:AAGIDR1iCpEz0C9dVE8Qu1x8GOfCY03h82c"

# آیدی کانال یا آیدی عددی آن
CHANNEL_ID = "@Withoutcapbot"

app = Application.builder().token(TOKEN).build()


async def start(update, context):
    await update.message.reply_text(
        "سلام، برای شروع یک ویدئو بفرست."
    )


async def video(update, context):
    context.user_data["video"] = update.message.message_id

    await update.message.reply_text(
        "لطفاً متن توضیحات جدید را وارد کنید."
    )


async def caption(update, context):
    if "video" not in context.user_data:
        return

    await update.message.reply_text("در حال ارسال...")

    try:
        await context.bot.copy_message(
            chat_id=CHANNEL_ID,
            from_chat_id=update.effective_chat.id,
            message_id=context.user_data["video"],
            caption=update.message.text
        )

        await update.message.reply_text(
            "ویدئو با موفقیت در کانال منتشر شد. ✅"
        )

        del context.user_data["video"]

    except Exception as e:
        await update.message.reply_text(
            f"خطا در انتشار ویدئو: {e}"
        )


app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(
        filters.VIDEO | filters.Document.VIDEO,
        video
    )
)

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        caption
    )
)

app.run_polling()

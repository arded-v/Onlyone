
import os
import asyncio

os.system("pip install python-telegram-bot")

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters
)

TOKEN = "9048662977:AAGIDR1iCpEz0C9dVE8Qu1x8GOfCY03h82c"
CHANNEL_ID = "-1006075081744"
ADMIN_ID = 7826478913  # آیدی عددی تلگرام خودت

app = Application.builder().token(TOKEN).build()


async def temporary_message(update, text):
    msg = await update.message.reply_text(text)

    async def delete():
        await asyncio.sleep(3)
        try:
            await msg.delete()
        except Exception:
            pass

    asyncio.create_task(delete())


async def start(update, context):
    if update.effective_user.id != ADMIN_ID:
        return

    await temporary_message(
        update,
        "سلام! ربات آماده دریافت فایل است."
    )


async def receive(update, context):
    if update.effective_user.id != ADMIN_ID:
        return

    context.user_data["message_id"] = update.message.message_id

    await temporary_message(
        update,
        "لطفاً کپشن یا متن جدید را وارد کن."
    )


async def publish(update, context):
    if update.effective_user.id != ADMIN_ID:
        return

    if "message_id" not in context.user_data:
        return

    message_id = context.user_data["message_id"]

    status = await update.message.reply_text("در حال ارسال...")

    try:
        await context.bot.copy_message(
            chat_id=CHANNEL_ID,
            from_chat_id=update.effective_chat.id,
            message_id=message_id,
            caption=update.message.text
        )

        await status.delete()

        await temporary_message(
            update,
            "با موفقیت در کانال منتشر شد. ✅"
        )

        del context.user_data["message_id"]

    except Exception as e:
        await status.delete()

        await temporary_message(
            update,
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
        filters.VIDEO_NOTE |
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

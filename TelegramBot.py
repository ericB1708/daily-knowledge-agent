from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
import datetime
import os
import pytz
from dotenv import load_dotenv
from agentCore import get_rss_text, get_gemini_text, get_text, delete_tts, get_tts

load_dotenv()

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
MAX_LENGTH = 4000


async def send_audio(text, context: ContextTypes.DEFAULT_TYPE):
    audioName = get_tts(text)
    with open(audioName, "rb") as voice_message:
        await context.bot.send_voice(chat_id=CHAT_ID, voice=voice_message)
    delete_tts(audioName)


async def start_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("start")
    keyboard_layout = [
        [
            "📕 Neuer Rss Artikel",
            "🤖 Neuer Gemini Artikel",
        ],
        ["🎲 Neuer Random Artikel"],
    ]
    ready_keyboard = ReplyKeyboardMarkup(keyboard_layout, resize_keyboard=True)
    await update.message.reply_text(
        "Bot gestartet \n /geminiText- to get Random text from Gemini Brain \n /RssText - to get text from Rss with gemini summarized \n /text - get gemini or Rss text",
        reply_markup=ready_keyboard,
    )


async def handle_button_press(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text_from_user = update.message.text

    if text_from_user == "📕 Neuer Rss Artikel":
        await update.message.reply_text("Text wird generiert...")
        text = get_rss_text()
        for i in range(0, len(text), MAX_LENGTH):
            await update.message.reply_text(text[i : i + MAX_LENGTH])
        # await update.message.reply_text(text)
        await send_audio(text, context)
        print("finished")

    elif text_from_user == "🤖 Neuer Gemini Artikel":
        await update.message.reply_text("Text wird generiert...")
        data = get_gemini_text()
        final_text = f"🧠 **{data['title']}**\n\n{data['text']}"
        for i in range(0, len(final_text), MAX_LENGTH):
            await update.message.reply_text(final_text[i : i + MAX_LENGTH])
        # await update.message.reply_text(text)
        await send_audio(final_text, context)
        print("finished")

    elif text_from_user == "🎲 Neuer Random Artikel":
        await update.message.reply_text("Text wird generiert...")
        text = get_text()
        for i in range(0, len(text), MAX_LENGTH):
            await update.message.reply_text(text[i : i + MAX_LENGTH])
        # await update.message.reply_text(text)
        await send_audio(text)
        print("finished")

    else:
        await update.message.reply_text("Das habe ich leider nicht verstanden.")


async def send_other_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("Random text")
    await update.message.reply_text("Text wird generiert...")
    text = get_text()
    for i in range(0, len(text), MAX_LENGTH):
        await update.message.reply_text(text[i : i + MAX_LENGTH])
    # await update.message.reply_text(text)
    await send_audio(text, context)
    print("finished")


async def send_random_gemini_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("get other gemini text")
    await update.message.reply_text("Text wird generiert...")
    data = get_gemini_text()
    final_text = f"🧠 **{data['title']}**\n\n{data['text']}"
    for i in range(0, len(final_text), MAX_LENGTH):
        await update.message.reply_text(final_text[i : i + MAX_LENGTH])
    # await update.message.reply_text(text)
    await send_audio(final_text, context)
    print("finished")


async def send_random_rss_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("get other gemini text")
    await update.message.reply_text("Text wird generiert...")
    text = get_rss_text()
    for i in range(0, len(text), MAX_LENGTH):
        await update.message.reply_text(text[i : i + MAX_LENGTH])
    # await update.message.reply_text(text)
    await send_audio(text, context)
    print("finished")


async def send_daily_morning_text(context: ContextTypes.DEFAULT_TYPE):
    print("morning text")
    await context.bot.send_message(chat_id=CHAT_ID, text="-----------------------")
    text = get_text()
    for i in range(0, len(text), MAX_LENGTH):
        chunk = text[i : i + MAX_LENGTH]
        await context.bot.send_message(chat_id=CHAT_ID, text=chunk)
    await send_audio(text, context)
    print("finished")


if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start_text))
    app.add_handler(CommandHandler("geminiText", send_random_gemini_text))
    app.add_handler(CommandHandler("RssText", send_random_rss_text))
    app.add_handler(CommandHandler("text", send_other_text))

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_button_press)
    )
    timezone = pytz.timezone("Europe/Berlin")
    timer = datetime.time(hour=7, minute=0, second=0, tzinfo=timezone)

    app.job_queue.run_daily(send_daily_morning_text, time=timer)

    print("Bot is live and now listening")
    app.run_polling()

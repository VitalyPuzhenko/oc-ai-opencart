from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from agents.parser import parse_task
from agents.task_store import save_task

async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    task = parse_task(text)

    if task["intent"] == "unknown":
        await update.message.reply_text("🤷 Не розпізнав задачу")
        return

    task_id = save_task(task)

    await update.message.reply_text(
        f"✅ Задача збережена\nID: {task_id}\nIntent: {task['intent']}"
    )

def run_bot(token):
    app = ApplicationBuilder().token(token).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handler))
    print("Bot started...")
    app.run_polling()
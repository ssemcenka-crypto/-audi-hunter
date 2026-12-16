import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

MODELS = ["Audi A5", "Audi S5", "Audi A4", "Audi S4", "Audi A6"]
MIN_PRICE = 0
MAX_PRICE = 15000
MIN_YEAR = 2013
MAX_YEAR = 2017
PAUSED = False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Audi Hunter aktyvus! Naudok /help komandą."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/models – modeliai\n"
        "/price – kainos filtras\n"
        "/years – metų filtras\n"
        "/status – nustatymai\n"
        "/pause – pristabdyti\n"
        "/resume – tęsti"
    )

async def models(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(", ".join(MODELS))

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Kaina: {MIN_PRICE}–{MAX_PRICE} €")

async def years(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Metai: {MIN_YEAR}–{MAX_YEAR}")

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Modeliai: {', '.join(MODELS)}\n"
        f"Kaina: iki {MAX_PRICE} €\n"
        f"Metai: {MIN_YEAR}–{MAX_YEAR}\n"
        f"Būsena: {'Pristabdytas' if PAUSED else 'Aktyvus'}"
    )

async def pause(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global PAUSED
    PAUSED = True
    await update.message.reply_text("Audi Hunter pristabdytas.")

async def resume(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global PAUSED
    PAUSED = False
    await update.message.reply_text("Audi Hunter tęsiamas.")

def main():
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    app = Application.builder().token(token).build()

    commands = [
        ("start", start), ("help", help_cmd),
        ("models", models), ("price", price),
        ("years", years), ("status", status),
        ("pause", pause), ("resume", resume)
    ]

    for name, function in commands:
        app.add_handler(CommandHandler(name, function))

    app.run_polling()

if __name__ == "__main__":
    main()

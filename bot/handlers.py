from telegram import Update
from telegram.ext import CallbackContext
import requests


def start_command(update: Update, context: CallbackContext):
    update.message.reply_text("Assalomu alaykum!")


def ban_command(update: Update, context: CallbackContext):
    update.message.reply_text("Ban!")


def help_command(update: Update, context: CallbackContext):
    update.message.reply_text("Help!")


def usd_to_uzs(update, context):
    if not context.args:
        update.message.reply_text("Masalan: /converte 10")
        return

    text = context.args[0]

    if not text.replace(".", "", 1).isdigit():
        update.message.reply_text("Faqat raqam yozing")
        return

    usd = float(text)

    url = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"
    data = requests.get(url).json()

    for valyuta in data:
        if valyuta["Ccy"] == "USD":
            kurs = float(valyuta["Rate"])
            uzs = usd * kurs
            update.message.reply_text(f"{usd} USD = {uzs:.2f} UZS")
            return

    update.message.reply_text("USD kursi topilmadi")

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)
import random
import asyncio

# Participantes
participantes = {}

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    teclado = [
        [InlineKeyboardButton("🎉 Participar", callback_data="participar")],
        [InlineKeyboardButton("⏱ Iniciar sorteo (5s)", callback_data="iniciar_sorteo")]
    ]
    reply_markup = InlineKeyboardMarkup(teclado)

    await update.message.reply_text(
        "🎉 MINHONNIE SORTEOS 🎉\n\nPresiona un botón:",
        reply_markup=reply_markup
    )

# Botón participar
async def boton_participar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user = query.from_user
    participantes[user.id] = user.full_name

    await query.message.reply_text(
        f"✅ {user.full_name} está participando"
    )

# Botón iniciar sorteo (5 segundos)
async def iniciar_sorteo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if not participantes:
        await query.message.reply_text("❌ No hay participantes")
        return

    await query.message.reply_text("⏳ Sorteo iniciado...\nEsperando 5 segundos")

    # ⏱ Espera de 5 segundos
    await asyncio.sleep(5)

    ganador_id = random.choice(list(participantes.keys()))
    ganador_nombre = participantes[ganador_id]

    await query.message.reply_text(
        f"🏆 GANADOR DEL SORTEO 🏆\n\n{ganador_nombre}"
    )

    participantes.clear()

# 🔴 TOKEN (lo dejo exactamente como lo enviaste)
app = ApplicationBuilder().token(
    "8541063771:AAE96tp6GFJzggXMYrYCEzESAhUfUz6XSvA"
).build()

# Handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(boton_participar, pattern="participar"))
app.add_handler(CallbackQueryHandler(iniciar_sorteo, pattern="iniciar_sorteo"))

# ✅ MENSAJE FINAL: BOT EJECUTÁNDOSE
print("🤖 El bot ya se está ejecutando...")
print("✅ Esperando comandos en Telegram")

# Ejecutar bot
app.run_polling()


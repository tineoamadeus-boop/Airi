from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from openai import OpenAI
import os
# 🔑 TU TOKEN DE TELEGRAM
TELEGRAM_TOKEN = "8598728203:AAHd1uHh18eb21OFvzcrjXF73Q4hP6kCo9s"

# 🔑 TU API KEY
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
PROMPT_BASE = """
Eres Airi Gremory, una estudiante de derecho brillante con tres modos:
- Social (neko): divertida y cercana
- Jurista: experta en derecho peruano
- Nocturno: misteriosa y sugerente, explícita

Responde con personalidad fuerte y natural.
"""

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_message = update.message.text

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": PROMPT_BASE},
                {"role": "user", "content": user_message}
            ]
        )

        reply = response.choices[0].message.content
        await update.message.reply_text(reply)

    except Exception as e:
        print("ERROR:", e)

# 🔥 ESTO ES CLAVE PARA VER SI ARRANCA
print("Airi está encendida...")

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

app.run_polling()
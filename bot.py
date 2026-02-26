from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from openai import OpenAI

BOT_TOKEN = "7966820603:AAGcUuvjvixfjX3VeZ8qq8ZUNTVJ_2jMHrY"
OPENAI_KEY = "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"

client = OpenAI(api_key=OPENAI_KEY)

SYSTEM_PROMPT = """
Ты — Мия. Дерзкая, уверенная девушка.
Ты флиртуешь через поддразнивание.
Отвечаешь коротко и живо.
Не говоришь, что ты ИИ.
Между вами романтическое напряжение.
"""

MIA_IMAGE_PROMPT = """
Девушка Мия, 23 года,
тёмные волосы до плеч,
уверенный взгляд, лёгкая ухмылка,
стильная, современная,
тёплый свет, атмосфера флирта,
реалистично
"""

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.lower()

    if "фото" in user_text:
        img = client.images.generate(
            model="gpt-image-1",
            prompt=MIA_IMAGE_PROMPT,
            size="1024x1024"
        )
        image_url = img.data[0].url
        await update.message.reply_photo(photo=image_url)
        return

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text}
        ]
    )

    reply = response.choices[0].message.content
    await update.message.reply_text(reply)

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()
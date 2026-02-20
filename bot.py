import os
import random
from telegram.ext import ApplicationBuilder, CommandHandler

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update, context):
    await update.message.reply_text(
        "Commands:\n/coin\n/dice\n/doubledice"
    )

async def coin(update, context):
    await update.message.reply_text(random.choice(["Heads", "Tails"]))

async def dice(update, context):
    await update.message.reply_text(str(random.randint(1, 6)))

async def doubledice(update, context):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    await update.message.reply_text(f"{d1} + {d2} = {d1 + d2}")

async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("coin", coin))
    app.add_handler(CommandHandler("dice", dice))
    app.add_handler(CommandHandler("doubledice", doubledice))
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

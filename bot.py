import asyncio
import os
import threading
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from flask import Flask

BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

app = Flask(__name__)


@app.route("/")
def home():
    return "OK"


def run_flask():
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


@dp.message(CommandStart())
async def start(message: Message):
    await message.reply(
        "مرحبا هذا هوا رابط البانل  https://whitlockfinancials.com/gefhegolnqnjiv"
    )


async def main():
    threading.Thread(target=run_flask, daemon=True).start()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

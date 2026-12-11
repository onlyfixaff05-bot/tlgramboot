import asyncio
from aiogram import Bot, Dispatcher
bot=Bot(token='9255757809:AAHYW-Zrax27n5gdqv_KxALE--_mXti-iDk')
dp=Dispatcher() 
@dp.message()
async def start(message):
	await message.reply(' مرحبا هذا هوا رابط البانل  https://whitlockfinancials.com/gefhegolnqnjiv')
asyncio.run(dp.start_polling(bot))
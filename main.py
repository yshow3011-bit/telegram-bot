import logging
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = 8699692793:AAF2-kX47D_PSFqBReXvkCqASIfXtPbTa9U

GROUP_ID = -1001234567890  # позже поменяем на твою группу

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

user_data = {}

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    user_data[message.from_user.id] = {}
    await message.answer("Привет 👋\nНапиши свой город:")

@dp.message_handler()
async def form(message: types.Message):
    user_id = message.from_user.id

    if user_id not in user_data:
        user_data[user_id] = {}

    data = user_data[user_id]

    if "city" not in data:
        data["city"] = message.text
        await message.answer("Теперь напиши текст объявления:")
        return

    if "text" not in data:
        data["text"] = message.text
        await message.answer("Можешь отправить фото или написать 'пропустить'")
        return

    if message.text.lower() == "пропустить":
        await publish(message, None)

@dp.message_handler(content_types=['photo'])
async def photo(message: types.Message):
    user_id = message.from_user.id
    data = user_data.get(user_id, {})

    if "text" in data:
        photo_id = message.photo[-1].file_id
        await publish(message, photo_id)

async def publish(message, photo_id):
    user_id = message.from_user.id
    data = user_data[user_id]

    text = f"""
🌍 Город: {data['city']}

📝 Описание:
{data['text']}
"""

    if photo_id:
        await bot.send_photo(GROUP_ID, photo_id, caption=text)
    else:
        await bot.send_message(GROUP_ID, text)

    await message.answer("Анкета отправлена 🔥")
    user_data.pop(user_id, None)

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)

from aiogram import Bot,Dispatcher,types,F
import asyncio
from aiogram.filters import Command,CommandStart
from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup,CallbackQuery
import random

inline_menu=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📑 Mini vazifa",callback_data="mini task"),
            InlineKeyboardButton(text="✅ Bajarildi",callback_data="Done") 
        ]
    ],
    resize_keyboard=True
)


TOKEN="8431715407:AAEa8h9bffqHtTYwrpkJ2RV1ugY0abQZofY"
bot=Bot(token=TOKEN)
dp=Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Assalomu alaykum",reply_markup=inline_menu)

daily_tasks=["10 ta yangi so'z 10:00 dan 10:30 gacha yodlash yodlash","kitob o'qish 12:00 dan 13:00 gacha","uylarni yig'ishtirish 13:30 dan 13:40 gacha"]

#2-vazifa: Kundalik Vazifalar va Eslatmalar (Daily Tasks Engine)
@dp.callback_query()
async def start(call:CallbackQuery):
    data=call.data
    if data=="mini task":
        await call.message.answer(f"{random.choice(daily_tasks)}")          #-->Uy ishi shu 2-vazifani telegramdan ko'rib 23:00 gacha dadline oxirgacha qilish
        await call.answer()
    elif data=="Done":
        await call.message.answer("Siz muvaffaqiyatli vazifalarni bajardingiz va dam olishingiz mumkin")
        await call.answer()

async def main():
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())
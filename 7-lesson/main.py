import asyncio
from aiogram import Bot, Dispatcher
from handler import setup_message_router

API_TOKEN = "8497490031:AAHLF9TWOE2gAJ_xba5vXv_o0J58ZRNCYAA"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()


async def on_startup(dispatcher: Dispatcher):
    await bot.send_message(chat_id="7949616031",
                           text="Bot ishga tushdi")


async def main():
    handler_router = setup_message_router()
    dp.include_router(handler_router)

    await bot.delete_webhook(drop_pending_updates=True)

    await on_startup(dp)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

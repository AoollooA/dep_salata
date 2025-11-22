import asyncio
from aiogram import Bot, Dispatcher
from app.config import load_config
from app.handlers.user_handler import user_router


class BotApp:
    def __init__(self):
        self.config = load_config()
        self.bot = Bot(token = self.config.bot_token)
        self.dp = Dispatcher()
        
        self.dp.include_router(user_router)
        
    async def run(self):
        print("Start!")
        
        await self.bot.delete_webhook(drop_pending_updates=True)
        try:
            await self.dp.start_polling(self.bot)
        finally:
            await self.bot.session.close()
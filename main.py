import asyncio
import logging
from app.core import BotApp

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    runner = BotApp()
    try:
        asyncio.run(runner.run())
    except KeyboardInterrupt:
        print("STOP")
import os
from dataclasses import dataclass
from dotenv import load_dotenv

@dataclass
class Config:
    bot_token: str
    
def load_config() -> Config:
    load_dotenv()
    token = os.getenv("TOKEN")
    if not token:
        raise ValueError("NONO YOU DON`T GO TO THE DEPALKA, YOU GO NAHUI")
    return Config(bot_token=token)
from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

class BinanceClient:

    def __init__(self):

        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        self.client = Client(
            api_key,
            api_secret,
            testnet=True
        )

        self.client.REQUEST_TIMEOUT = 30
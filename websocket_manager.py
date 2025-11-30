import json
import threading
import websocket
from logger import log

class DepthStream:
    def __init__(self, symbol="bnbusdt", callback=None):
        self.symbol = symbol.lower()
        self.callback = callback
        self.ws = None

    def start(self):
        url = f"wss://fstream.binance.com/ws/{self.symbol}@bookTicker"
        self.ws = websocket.WebSocketApp(
            url,
            on_message=self.on_msg,
            on_error=self.on_error,
            on_close=self.on_close,
        )
        thread = threading.Thread(target=self.ws.run_forever)
        thread.daemon = True
        thread.start()

    def on_msg(self, ws, msg):
        data = json.loads(msg)
        bid = float(data["b"])
        ask = float(data["a"])
        if self.callback:
            self.callback(bid, ask)

    def on_error(self, ws, err):
        log("ws", f"ERROR: {err}")

    def on_close(self, ws):
        log("ws", "closed → reconnect")
        self.start()

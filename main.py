from binance_client import BinanceClient
from websocket_manager import DepthStream
from order_manager import OrderManager
from command_handler import parse
from config import Config

client = BinanceClient(Config.KEY, Config.SECRET, Config.BASE_URL)
mgr = OrderManager(client)

def on_depth(bid, ask):
    mgr.update_book(bid, ask)

# start websocket
DepthStream("bnbusdt", on_depth).start()

print("BOT STARTED")
print("Type: order")

while True:
    cmd = input("> ")

    if cmd == "order":
        side = input("Long / Short? ").strip().upper()
        side = "BUY" if side == "LONG" else "SELL"
        price = float(input("Entry Price: "))
        qty = float(input("Volume: "))

        mgr.open(side, price, qty)

    else:
        action, value = parse(cmd)

        if action == "pause":
            mgr.pause()

        elif action == "resume":
            mgr.resume()

        elif action == "tick":
            mgr.ticks = value

        elif action == "add":
            mgr.add_volume(value)

        elif action == "close_all":
            print("Đóng toàn bộ (chưa implement v1)")

        elif action == "close_pct":
            print("Đóng % volume (chưa implement v1)")

    # auto modify
    mgr.try_modify()

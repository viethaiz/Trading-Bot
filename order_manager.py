import time
from config import Config
from utils import price_with_ticks, in_allowed_range
from logger import log

class OrderManager:
    def __init__(self, client):
        self.client = client
        self.orderId = None
        self.side = None
        self.entry = None
        self.qty_total = 0
        self.qty_filled = 0
        self.qty_remain = 0
        self.ticks = Config.TICKS_OPT
        self.last_modify = 0
        self.paused = False
        self.best_bid = 0
        self.best_ask = 0

    # ------------------------
    # WS update
    # ------------------------
    def update_book(self, bid, ask):
        self.best_bid = bid
        self.best_ask = ask

    # ------------------------
    # Open
    # ------------------------
    def open(self, side, price, qty):
        self.side = side
        self.entry = price
        self.qty_total = qty
        self.qty_remain = qty

        if side == "BUY":
            px = price_with_ticks(self.best_bid, self.ticks)
        else:
            px = price_with_ticks(self.best_ask, -self.ticks)

        order = self.client.place_limit("BNBUSDT", side, qty, px)
        self.orderId = order.get("orderId")

        log("open_order", f"opened #{self.orderId}")
        return order

    # ------------------------
    # Modify
    # ------------------------
    def try_modify(self):
        if self.paused:
            return

        now = time.time() * 1000
        if now - self.last_modify < Config.MODIFY_MIN_GAP_MS:
            return

        # price deviation check
        if self.side == "BUY":
            target = price_with_ticks(self.best_bid, self.ticks)
        else:
            target = price_with_ticks(self.best_ask, -self.ticks)

        if not in_allowed_range(self.entry, target):
            log("modify_order", "OUT OF RANGE → skip modify")
            return

        # apply modify
        self.last_modify = now
        self.client.cancel("BNBUSDT", self.orderId)

        new_order = self.client.place_limit("BNBUSDT", self.side, self.qty_remain, target)
        self.orderId = new_order.get("orderId")

        log("modify_order", f"modified → new #{self.orderId} @ {target}")
        return new_order

    # ------------------------
    # Add volume
    # ------------------------
    def add_volume(self, extra):
        self.qty_total += extra
        self.qty_remain += extra
        log("modify_order", f"ADD VOLUME {extra} → new total {self.qty_total}")

    # ------------------------
    # Pause / Resume
    # ------------------------
    def pause(self):
        self.paused = True
        log("modify_order", "PAUSED")

    def resume(self):
        self.paused = False
        log("modify_order", "RESUMED")

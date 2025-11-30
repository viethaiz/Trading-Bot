import math
from config import Config

def round_tick(price):
    step = Config.TICK_SIZE
    return math.floor(price / step) * step

def price_with_ticks(best_price, ticks):
    return round_tick(best_price + ticks * Config.TICK_SIZE)

def in_allowed_range(entry, new_price):
    diff = abs(new_price - entry) / entry
    return diff <= Config.ALLOWED_RANGE_PCT

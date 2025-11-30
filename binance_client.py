import time
import hmac
import hashlib
from urllib.parse import urlencode

import requests

from config import Config
from logger import log


class BinanceClient:
    """
    Client gọi API Binance Futures.
    Dùng key/secret trong .env và cơ chế signed request.
    """

    def __init__(self, key: str, secret: str, base_url: str):
        """Init client."""
        self.key = key
        self.secret = secret.encode()
        self.base_url = base_url

    # ----------------------------------------------------------------------
    # PRIVATE SIGNED REQUEST
    # ----------------------------------------------------------------------
    def signed(self, method: str, path: str, params: dict | None = None):
        """Gửi request signed tới Binance Futures."""
        if params is None:
            params = {}

        params["timestamp"] = int(time.time() * 1000)

        query = urlencode(params)
        signature = hmac.new(
            self.secret,
            query.encode(),
            hashlib.sha256
        ).hexdigest()

        query += f"&signature={signature}"

        headers = {"X-MBX-APIKEY": self.key}
        url = f"{self.base_url}{path}"

        # Thêm timeout để tránh treo chương trình
        timeout = 5

        if method == "GET":
            return requests.get(
                url, headers=headers, params=params, timeout=timeout
            ).json()

        if method == "POST":
            return requests.post(
                url, headers=headers, params=params, timeout=timeout
            ).json()

        if method == "DELETE":
            return requests.delete(
                url, headers=headers, params=params, timeout=timeout
            ).json()

        raise ValueError("Unsupported HTTP method")

    # ----------------------------------------------------------------------
    # PUBLIC PRICE
    # ----------------------------------------------------------------------
    def get_price(self, symbol: str = "BNBUSDT"):
        """Lấy best bid/ask của thị trường (bookTicker)."""
        url = f"{self.base_url}/fapi/v1/ticker/bookTicker"

        res = requests.get(
            url, params={"symbol": symbol}, timeout=3
        ).json()

        return float(res["bidPrice"]), float(res["askPrice"])

    # ----------------------------------------------------------------------
    # PLACE LIMIT ORDER
    # ----------------------------------------------------------------------
    def place_limit(self, symbol: str, side: str, qty: float, price: float):
        """Đặt LIMIT GTC theo khối lượng + giá."""
        log("open_order", f"Place {side} {qty} @ {price}")

        return self.signed(
            "POST",
            "/fapi/v1/order",
            {
                "symbol": symbol,
                "side": side,
                "type": "LIMIT",
                "timeInForce": "GTC",
                "quantity": qty,
                "price": price
            }
        )

    # ----------------------------------------------------------------------
    # CANCEL ORDER
    # ----------------------------------------------------------------------
    def cancel(self, symbol: str, order_id: int):
        """Huỷ lệnh theo orderId."""
        log("modify_order", f"Cancel {order_id}")

        return self.signed(
            "DELETE",
            "/fapi/v1/order",
            {"symbol": symbol, "orderId": order_id}
        )

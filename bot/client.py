"""Binance Futures Testnet HTTP client."""

from __future__ import annotations

import hashlib
import hmac
import json
import logging
import time
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class BinanceAPIError(Exception):
    """Raised when Binance API returns an error response."""


class BinanceNetworkError(Exception):
    """Raised when a network-level error occurs."""


class BinanceFuturesClient:
    """Simple wrapper around Binance Futures Testnet signed API endpoints."""

    def __init__(
        self,
        api_key: str,
        api_secret: str,
        base_url: str = "https://testnet.binancefuture.com",
        timeout: int = 15,
    ) -> None:
        self.api_key = api_key
        self.api_secret = api_secret.encode("utf-8")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.logger = logging.getLogger(self.__class__.__name__)

    def _sign_params(self, params: dict[str, Any]) -> dict[str, Any]:
        query = urlencode(params, doseq=True)
        signature = hmac.new(self.api_secret, query.encode("utf-8"), hashlib.sha256).hexdigest()
        signed_params = dict(params)
        signed_params["signature"] = signature
        return signed_params

    def _post(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        params["timestamp"] = int(time.time() * 1000)
        signed_params = self._sign_params(params)
        query = urlencode(signed_params, doseq=True)
        url = f"{self.base_url}{path}?{query}"
        self.logger.info("POST %s | params=%s", f"{self.base_url}{path}", {**params, "timestamp": "***"})

        request = Request(url=url, method="POST", headers={"X-MBX-APIKEY": self.api_key})
        try:
            with urlopen(request, timeout=self.timeout) as response:
                body = response.read().decode("utf-8")
                self.logger.info("Response status=%s body=%s", response.status, body)
                return json.loads(body)
        except HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            self.logger.error("API request error status=%s body=%s", exc.code, body)
            raise BinanceAPIError(body) from exc
        except URLError as exc:
            self.logger.exception("Network error while calling Binance API")
            raise BinanceNetworkError(str(exc)) from exc

    def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "newOrderRespType": "RESULT",
        }
        if order_type == "LIMIT":
            params.update(
                {
                    "price": price,
                    "timeInForce": "GTC",
                }
            )

        return self._post("/fapi/v1/order", params)

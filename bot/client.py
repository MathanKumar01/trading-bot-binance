import logging
import os
from pathlib import Path
from typing import Optional

from binance.um_futures import UMFutures


def _read_dotenv_file() -> dict:
    """Read project-level .env entries into a dictionary.

    This keeps local development simple when env vars are not exported
    in the shell session.
    """
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return {}

    values = {}
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value:
            values[key] = value

    return values


class BinanceClient:
    """Small wrapper around Binance UMFutures client for testnet order requests."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        api_secret: Optional[str] = None,
        base_url: Optional[str] = None,
    ) -> None:
        dotenv_values = _read_dotenv_file()

        api_key = api_key or os.getenv("BINANCE_API_KEY") or dotenv_values.get("BINANCE_API_KEY")
        api_secret = api_secret or os.getenv("BINANCE_API_SECRET") or dotenv_values.get("BINANCE_API_SECRET")
        base_url = (
            base_url
            or os.getenv("BINANCE_BASE_URL")
            or dotenv_values.get("BINANCE_BASE_URL")
            or "https://testnet.binancefuture.com"
        )

        if not api_key or not api_secret:
            raise ValueError("Missing API credentials. Set BINANCE_API_KEY and BINANCE_API_SECRET.")

        self._client = UMFutures(key=api_key, secret=api_secret, base_url=base_url)
        self._base_url = base_url

    @property
    def base_url(self) -> str:
        return self._base_url

    def new_order(self, **params):
        logging.info("Submitting order to Binance: %s", {"symbol": params.get("symbol"), "side": params.get("side"), "type": params.get("type")})
        return self._client.new_order(**params)

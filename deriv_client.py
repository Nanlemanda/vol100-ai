"""
=========================================================
Vol100-AI
Deriv WebSocket Client
=========================================================

Responsibilities
----------------
✓ Connect to Deriv WebSocket
✓ Authenticate
✓ Download historical candles
✓ Stream live candles
✓ Save datasets
✓ Return pandas DataFrames
✓ Automatic reconnect

Author: ChatGPT
"""

from __future__ import annotations

import asyncio
import json
import logging
import time
from pathlib import Path
from typing import Optional, List, Dict, Any

import pandas as pd
import websockets

from config import (
    API_TOKEN,
    DERIV_WS,
    SYMBOL,
    GRANULARITY,
    DATASET_FILE,
    HISTORICAL_CANDLES,
    LOG_FILE,
    LOG_LEVEL,
)

# ==========================================================
# Logging
# ==========================================================

logger = logging.getLogger("Vol100-AI")

logger.setLevel(LOG_LEVEL)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

file_handler = logging.FileHandler(LOG_FILE)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

console_handler = logging.StreamHandler()

console_handler.setFormatter(formatter)

logger.addHandler(console_handler)


# ==========================================================
# Client
# ==========================================================

class DerivClient:

    """
    Professional websocket client.

    Features

    - authentication
    - reconnect
    - historical download
    - live candles
    - dataframe conversion
    """

    def __init__(self):

        self.websocket = None

        self.connected = False

        self.authorized = False

        self.req_id = 1

    # ------------------------------------------------------

    async def connect(self):

        """
        Connect to websocket.
        """

        while True:

            try:

                logger.info("Connecting to Deriv...")

                self.websocket = await websockets.connect(
                    DERIV_WS,
                    ping_interval=20,
                    ping_timeout=20,
                    close_timeout=5,
                    max_size=None
                )

                self.connected = True

                logger.info("Connected.")

                await self.authorize()

                return

            except Exception as e:

                logger.exception(e)

                logger.info("Retrying in 5 seconds...")

                await asyncio.sleep(5)

    # ------------------------------------------------------

    async def disconnect(self):

        if self.websocket is not None:

            await self.websocket.close()

        self.connected = False

        self.authorized = False

    # ------------------------------------------------------

    async def authorize(self):

        """
        Authenticate.
        """

        payload = {

            "authorize": API_TOKEN

        }

        await self.send(payload)

        response = await self.receive()

        if "error" in response:

            raise Exception(response["error"]["message"])

        self.authorized = True

        logger.info("Authorization successful.")

    # ------------------------------------------------------

    async def send(self, payload: Dict[str, Any]):

        payload["req_id"] = self.req_id

        self.req_id += 1

        await self.websocket.send(

            json.dumps(payload)

        )

    # ------------------------------------------------------

    async def receive(self):

        message = await self.websocket.recv()

        return json.loads(message)

    # ------------------------------------------------------

    async def ping(self):

        """
        Keep websocket alive.
        """

        while True:

            try:

                await self.send({"ping": 1})

                await asyncio.sleep(30)

            except Exception:

                logger.exception("Ping failed.")

                break

    # ------------------------------------------------------

    async def reconnect(self):

        """
        Reconnect automatically.
        """

        logger.warning("Reconnecting...")

        await self.disconnect()

        await self.connect()

    # ------------------------------------------------------

    async def request_history(
        self,
        count: int = HISTORICAL_CANDLES
    ) -> Dict:

        """
        Request historical candles.
        """

        payload = {

            "ticks_history": SYMBOL,

            "style": "candles",

            "granularity": GRANULARITY,

            "count": count,

            "end": "latest",

            "adjust_start_time": 1

        }

        await self.send(payload)

        response = await self.receive()

        if "error" in response:

            raise Exception(response["error"]["message"])

        return response

    # ------------------------------------------------------

    @staticmethod
    def candles_to_dataframe(
        response: Dict
    ) -> pd.DataFrame:

        """
        Convert candle JSON into DataFrame.
        """

        candles = response["candles"]

        df = pd.DataFrame(candles)

        df.rename(
            columns={
                "epoch": "time"
            },
            inplace=True
        )

        df["time"] = pd.to_datetime(
            df["time"],
            unit="s"
        )

        df = df[
            [
                "time",
                "open",
                "high",
                "low",
                "close"
            ]
        ]

        df.sort_values(
            "time",
            inplace=True
        )

        df.reset_index(
            drop=True,
            inplace=True
        )

        return df

"""
====================================================
Vol100-AI Configuration
====================================================

Central configuration for the entire framework.

Every module imports values from here.

Author: ChatGPT
"""

from pathlib import Path

# ==========================================================
# PROJECT
# ==========================================================

PROJECT_NAME = "Vol100-AI"

ROOT = Path(__file__).parent

DATASET_DIR = ROOT / "datasets"
MODEL_DIR = ROOT / "models"
LOG_DIR = ROOT / "logs"

DATASET_DIR.mkdir(exist_ok=True)
MODEL_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# ==========================================================
# DERIV
# ==========================================================

# Paste your API Token here
API_TOKEN = "PASTE_YOUR_TOKEN_HERE"

# Official Deriv websocket
DERIV_WS = "wss://ws.derivws.com/websockets/v3?app_id=1089"

# Symbol
SYMBOL = "R_100"

# 15 minutes
GRANULARITY = 900

# ==========================================================
# HISTORICAL DATA
# ==========================================================

# Number of candles to request

HISTORICAL_CANDLES = 100000

# Dataset filename

DATASET_FILE = DATASET_DIR / "vol100_m15.csv"

# ==========================================================
# INDICATORS
# ==========================================================

EMA_FAST = 20
EMA_SLOW = 50
EMA_TREND = 200

RSI_PERIOD = 14

ATR_PERIOD = 14

ADX_PERIOD = 14

MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9

BB_PERIOD = 20
BB_STD = 2

CCI_PERIOD = 20

STOCH_PERIOD = 14

WILLIAMS_PERIOD = 14

ROC_PERIOD = 10

MOMENTUM_PERIOD = 10

# ==========================================================
# FEATURE ENGINEERING
# ==========================================================

SWING_LOOKBACK = 10

BODY_RATIO = 0.60

PINBAR_WICK_RATIO = 2.0

DOJI_THRESHOLD = 0.10

# ==========================================================
# AI
# ==========================================================

TARGET_SHIFT = 1

CONFIDENCE_THRESHOLD = 0.80

TEST_SIZE = 0.20

RANDOM_STATE = 42

# ==========================================================
# XGBOOST
# ==========================================================

XGB_PARAMS = {

    "max_depth": 6,

    "learning_rate": 0.05,

    "n_estimators": 400,

    "subsample": 0.90,

    "colsample_bytree": 0.90,

    "objective": "binary:logistic",

    "eval_metric": "logloss",

    "random_state": RANDOM_STATE

}

# ==========================================================
# BACKTEST
# ==========================================================

INITIAL_BALANCE = 1000

TRADE_SIZE = 1

# Binary payout

PAYOUT = 0.85

# ==========================================================
# LIVE
# ==========================================================

SAVE_EVERY_NEW_CANDLE = True

PRINT_SIGNALS = True

# ==========================================================
# OPTUNA
# ==========================================================

N_TRIALS = 200

TIMEOUT = None

# ==========================================================
# LOGGING
# ==========================================================

LOG_FILE = LOG_DIR / "vol100_ai.log"

LOG_LEVEL = "INFO"
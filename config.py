"""config.py — configuración central del bot. Todo ajustable por env TG_*."""
import os

# --- Telegram ---
TOKEN_FILE = os.environ.get("TG_TOKEN_FILE", os.path.expanduser("~/.tg_token"))
CHAT_FILE = os.environ.get("TG_CHAT_FILE", os.path.expanduser("~/.tg_chatid"))

# --- LLM / router ---
LLAMA_URL = os.environ.get("TG_LLAMA_URL", "http://localhost:8080/v1/chat/completions")
ROUTER_URL = os.environ.get("TG_ROUTER_URL", "http://localhost:8080")
MODEL_FILE = os.environ.get("TG_MODEL_FILE", os.path.expanduser("~/.tg-bot/model"))
DEFAULT_MODEL = os.environ.get("TG_BOT_MODEL", "Qwen4-92K")
VISION_MODEL = os.environ.get("TG_VISION_MODEL", "")
USE_ROUTER_TOOLS = os.environ.get("TG_USE_ROUTER_TOOLS", "1") == "1"
CTX_LIMIT = int(os.environ.get("TG_CTX_LIMIT", "92000"))
MAX_TURNS = int(os.environ.get("TG_MAX_TURNS", "20"))

# --- Datos ---
DATA_DIR = os.environ.get("TG_DATA_DIR", os.path.expanduser("~/.tg-bot"))
AUDIO_DIR = os.environ.get("TG_AUDIO_DIR", os.path.expanduser("~/audio"))

# --- Voz ---
WHISPER_MODEL = os.environ.get("TG_WHISPER_MODEL", "base")
TTS_VOICE = os.environ.get("TG_TTS_VOICE", "es-ES-AlvaroNeural")

# --- Imágenes ---
VISION = os.environ.get("TG_VISION", "1") == "1"
PHOTO_DIR = os.environ.get("TG_PHOTO_DIR", os.path.expanduser("~/.tg-bot/photos"))
PHOTO_MAX_SIDE = int(os.environ.get("TG_PHOTO_MAX_SIDE", "1024"))

# --- Seguridad ---
SHELL_CONFIRM = os.environ.get("TG_SHELL_CONFIRM", "1") == "1"
SHELL_CONFIRM_TIMEOUT = int(os.environ.get("TG_SHELL_CONFIRM_TIMEOUT", "180"))

# --- Watchdog ---
MAX_STALL = int(os.environ.get("TG_MAX_STALL", "300"))

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(AUDIO_DIR, exist_ok=True)

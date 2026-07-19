"""Carga automática del archivo .env para sesiones de Python del proyecto."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
ENV_FILE = PROJECT_ROOT / ".env"

if ENV_FILE.exists():
    load_dotenv(ENV_FILE, override=False)
    os.environ.setdefault("PROJECT_ROOT", str(PROJECT_ROOT))

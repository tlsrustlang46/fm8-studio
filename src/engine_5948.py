# FM8 (v3.2.3) — Portable Workspace Helper (build 5948e350)
import json
import os
import platform

APP_METADATA = {
    "name": "FM8",
    "version": "v3.2.3",
    "build_id": "5948e350",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]

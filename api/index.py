"""Vercel serverless entrypoint for ClauseGuard (free Hobby tier)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("CLAUSEGUARD_DB", "/tmp/clauseguard.db")
from clauseguard.app import Handler, store
try:
    store.create_user("demo@clauseguard.app", "demo12345")
except Exception:
    pass
handler = Handler

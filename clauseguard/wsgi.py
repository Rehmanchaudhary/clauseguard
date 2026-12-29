"""WSGI adapter so ClauseGuard runs on serverless Python hosts (e.g. Vercel)."""
import json, os
os.environ.setdefault("CLAUSEGUARD_DB", "/tmp/clauseguard.db")
from .core import analyze, simulate_negotiation
from .store import Store, PLANS
from .ui import PAGE

store = Store(os.environ["CLAUSEGUARD_DB"])
try:
    store.create_user("demo@clauseguard.app", "demo12345")
except Exception:
    pass

def _json(start, obj, code=200):
    body = json.dumps(obj).encode()
    start(f"{code} OK", [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
    return [body]

def app(environ, start):
    path, method = environ.get("PATH_INFO", "/"), environ.get("REQUEST_METHOD", "GET")
    def auth():
        token = environ.get("HTTP_AUTHORIZATION", "").removeprefix("Bearer ").strip()
        return store.user_for_token(token) if token else None
    if method == "GET" and path == "/":
        body = PAGE.encode()
        start("200 OK", [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body)))])
        return [body]
    if method == "GET" and path == "/api/health":
        return _json(start, {"status": "ok", "service": "clauseguard", "offline_demo": True})
    if method == "GET" and path == "/api/me":
        user = auth()
        if not user: return _json(start, {"error": "unauthorized"}, 401)
        return _json(start, {"email": user["email"], "plan": user["plan"], "usage": store.usage(user["id"]),
                             "limit": PLANS[user["plan"]]["analyses_per_month"],
                             "analyses": store.list_analyses(user["id"])})
    if method == "GET" and path.startswith("/api/analyses/"):
        user = auth()
        if not user: return _json(start, {"error": "unauthorized"}, 401)
        parts = path.strip("/").split("/")
        try: item = store.get_analysis(user["id"], int(parts[2]))
        except (IndexError, ValueError): item = None
        if not item: return _json(start, {"error": "not found"}, 404)
        if len(parts) == 4 and parts[3] == "simulator":
            report = item.get("report") or {}
            sim = report.get("negotiation_simulator") or simulate_negotiation(
                report.get("findings", []), report.get("protections_missing", []))
            return _json(start, {"id": item["id"], "negotiation_simulator": sim})
        return _json(start, item) if len(parts) == 3 else _json(start, {"error": "not found"}, 404)
    if method == "POST":
        try:
            data = json.loads(environ["wsgi.input"].read(int(environ.get("CONTENT_LENGTH") or 0)) or b"{}")
            if path == "/api/signup":
                store.create_user(data["email"], data["password"])
                token, user = store.login(data["email"], data["password"])
                return _json(start, {"token": token, "email": user["email"], "plan": user["plan"]}, 201)
            if path == "/api/login":
                token, user = store.login(data["email"], data["password"])
                return _json(start, {"token": token, "email": user["email"], "plan": user["plan"]})
            if path == "/api/analyze":
                user = auth()
                if not user: return _json(start, {"error": "unauthorized"}, 401)
                report = analyze(data.get("text", "")).to_dict()
                aid = store.save_analysis(user, data.get("title", ""), report)
                return _json(start, {"id": aid, "report": report, "usage": store.usage(user["id"]),
                                     "limit": PLANS[user["plan"]]["analyses_per_month"]})
        except PermissionError as e:
            return _json(start, {"error": str(e), "upgrade": True}, 402)
        except (ValueError, KeyError) as e:
            return _json(start, {"error": str(e)}, 400)
    return _json(start, {"error": "not found"}, 404)

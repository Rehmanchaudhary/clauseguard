"""ClauseGuard SaaS web app. Pure stdlib: python -m clauseguard.app"""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, simulate_negotiation
from .store import Store, PLANS
from .ui import PAGE

store = Store(os.environ.get("CLAUSEGUARD_DB", "clauseguard.db"))

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def body(self):
        return json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
    def auth(self):
        token = self.headers.get("Authorization", "").removeprefix("Bearer ").strip()
        return store.user_for_token(token) if token else None

    def do_GET(self):
        if self.path == "/":
            body = PAGE.encode(); self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
        elif self.path == "/api/health":
            self.send_json({"status": "ok", "service": "clauseguard", "offline_demo": True})
        elif self.path == "/api/me":
            user = self.auth()
            if not user: return self.send_json({"error": "unauthorized"}, 401)
            self.send_json({"email": user["email"], "plan": user["plan"],
                            "usage": store.usage(user["id"]),
                            "limit": PLANS[user["plan"]]["analyses_per_month"],
                            "analyses": store.list_analyses(user["id"])})
        elif self.path.startswith("/api/analyses/"):
            user = self.auth()
            if not user: return self.send_json({"error": "unauthorized"}, 401)
            parts = self.path.strip("/").split("/")
            try:
                item = store.get_analysis(user["id"], int(parts[2]))
            except (IndexError, ValueError):
                item = None
            if not item:
                return self.send_json({"error": "not found"}, 404)
            if len(parts) == 4 and parts[3] == "simulator":
                # Negotiation Impact Simulator for a saved analysis; reports
                # saved before the feature existed are re-simulated on read.
                report = item.get("report") or {}
                simulator = report.get("negotiation_simulator") or simulate_negotiation(
                    report.get("findings", []), report.get("protections_missing", []))
                self.send_json({"id": item["id"], "negotiation_simulator": simulator})
            elif len(parts) == 3:
                self.send_json(item)
            else:
                self.send_json({"error": "not found"}, 404)
        else:
            self.send_json({"error": "not found"}, 404)

    def do_POST(self):
        try:
            data = self.body()
            if self.path == "/api/signup":
                uid = store.create_user(data["email"], data["password"])
                token, user = store.login(data["email"], data["password"])
                self.send_json({"token": token, "email": user["email"], "plan": user["plan"]}, 201)
            elif self.path == "/api/login":
                token, user = store.login(data["email"], data["password"])
                self.send_json({"token": token, "email": user["email"], "plan": user["plan"]})
            elif self.path == "/api/analyze":
                user = self.auth()
                if not user: return self.send_json({"error": "unauthorized"}, 401)
                report = analyze(data.get("text", "")).to_dict()
                aid = store.save_analysis(user, data.get("title", ""), report)
                self.send_json({"id": aid, "report": report,
                                "usage": store.usage(user["id"]),
                                "limit": PLANS[user["plan"]]["analyses_per_month"]})
            else:
                self.send_json({"error": "not found"}, 404)
        except PermissionError as e:
            self.send_json({"error": str(e), "upgrade": True}, 402)
        except (ValueError, KeyError) as e:
            self.send_json({"error": str(e)}, 400)

def main():
    port = int(os.environ.get("PORT", "8000"))
    print(f"ClauseGuard running at http://localhost:{port}  (demo account: demo@clauseguard.app / demo12345)")
    try:
        store.create_user("demo@clauseguard.app", "demo12345")
    except ValueError:
        pass
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()

if __name__ == "__main__":
    main()

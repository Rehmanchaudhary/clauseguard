"""SQLite store: accounts, sessions, workspaces, analyses, usage metering."""
import hashlib, hmac, secrets, sqlite3, time, json, os

PLANS = {"free": {"analyses_per_month": 5, "seats": 1},
         "pro": {"analyses_per_month": 200, "seats": 10},
         "team": {"analyses_per_month": 2000, "seats": 50}}

def hash_password(password: str, salt: str | None = None) -> tuple[str, str]:
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 120_000)
    return salt, digest.hex()

class Store:
    def __init__(self, path=None):
        self.db = sqlite3.connect(path or os.environ.get("CLAUSEGUARD_DB", "clauseguard.db"),
                                  check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, email TEXT UNIQUE,
          salt TEXT, pw TEXT, plan TEXT DEFAULT 'free', created REAL);
        CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, user_id INTEGER, expires REAL);
        CREATE TABLE IF NOT EXISTS analyses(id INTEGER PRIMARY KEY, user_id INTEGER,
          title TEXT, risk_score INTEGER, grade TEXT, report TEXT, created REAL);
        CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, user_id INTEGER,
          action TEXT, detail TEXT, created REAL);""")

    def create_user(self, email, password):
        if "@" not in email or len(password) < 8:
            raise ValueError("Valid email and password of 8+ characters required.")
        salt, pw = hash_password(password)
        try:
            cur = self.db.execute("INSERT INTO users(email,salt,pw,created) VALUES(?,?,?,?)",
                                  (email.lower(), salt, pw, time.time())); self.db.commit()
        except sqlite3.IntegrityError:
            raise ValueError("Account already exists for this email.")
        return cur.lastrowid

    def login(self, email, password):
        row = self.db.execute("SELECT * FROM users WHERE email=?", (email.lower(),)).fetchone()
        if not row: raise ValueError("Invalid email or password.")
        _, pw = hash_password(password, row["salt"])
        if not hmac.compare_digest(pw, row["pw"]): raise ValueError("Invalid email or password.")
        token = secrets.token_urlsafe(32)
        self.db.execute("INSERT INTO sessions VALUES(?,?,?)", (token, row["id"], time.time() + 7*86400))
        self.db.commit(); self.audit(row["id"], "login", email.lower())
        return token, dict(row)

    def user_for_token(self, token):
        row = self.db.execute("""SELECT u.* FROM sessions s JOIN users u ON u.id=s.user_id
          WHERE s.token=? AND s.expires>?""", (token, time.time())).fetchone()
        return dict(row) if row else None

    def usage(self, user_id):
        month_ago = time.time() - 30*86400
        n = self.db.execute("SELECT COUNT(*) c FROM analyses WHERE user_id=? AND created>?",
                            (user_id, month_ago)).fetchone()["c"]
        return n

    def save_analysis(self, user, title, report):
        limit = PLANS[user["plan"]]["analyses_per_month"]
        if self.usage(user["id"]) >= limit:
            raise PermissionError(f"Monthly limit reached on {user['plan']} plan ({limit}). Upgrade to continue.")
        cur = self.db.execute("INSERT INTO analyses(user_id,title,risk_score,grade,report,created) VALUES(?,?,?,?,?,?)",
            (user["id"], title or "Untitled contract", report["risk_score"], report["grade"],
             json.dumps(report), time.time())); self.db.commit()
        self.audit(user["id"], "analysis", title or "Untitled")
        return cur.lastrowid

    def list_analyses(self, user_id):
        rows = self.db.execute("SELECT id,title,risk_score,grade,created FROM analyses WHERE user_id=? ORDER BY id DESC",
                               (user_id,)).fetchall()
        return [dict(r) for r in rows]

    def get_analysis(self, user_id, analysis_id):
        row = self.db.execute("SELECT * FROM analyses WHERE id=? AND user_id=?",
                              (analysis_id, user_id)).fetchone()
        if not row: return None
        d = dict(row); d["report"] = json.loads(d["report"]); return d

    def audit(self, user_id, action, detail):
        self.db.execute("INSERT INTO audit(user_id,action,detail,created) VALUES(?,?,?,?)",
                        (user_id, action, detail, time.time())); self.db.commit()

"""Test users on the isolated server, through its public API (never the live one).
  friends.py check <inbox>            signs two users up, reads their codes, verifies, signs in; exit 1 on failure
  friends.py live <inbox> <username>  the same two users, then keeps them alive: one asks <username> to be
                                      friends, both accept requests and answer messages
Prints step names and HTTP codes only: the log of a public repo is public."""
import json, os, re, secrets, sys, time, urllib.error, urllib.request

BASE = "http://127.0.0.1:3000"
MODE, INBOX = sys.argv[1], sys.argv[2]


def call(method, path, body=None, token=None, ip="10.9.0.1"):
    headers = {"content-type": "application/json", "x-auth-mode": "bearer", "x-forwarded-for": ip}
    if token:
        headers["authorization"] = "Bearer " + token
    req = urllib.request.Request(BASE + path, method=method, headers=headers,
                                 data=None if body is None else json.dumps(body).encode())
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            code, raw = r.status, r.read()
    except urllib.error.HTTPError as e:
        code, raw = e.code, e.read()
    except OSError:
        return 0, {}
    try:
        return code, json.loads(raw)
    except ValueError:
        return code, {}


def need(name, code, ok=True):
    good = code == 200 and ok
    print(f"{'PASS' if good else 'FAIL'} {name} (HTTP {code})", flush=True)
    if not good:
        sys.exit(1)


def code_for(email):
    for _ in range(30):
        mails = open(INBOX, encoding="utf-8").read().split("--- mail ")
        for m in reversed(mails):
            if f"To: {email}\n" in m:
                found = re.search(r"(?<!\d)\d{6}(?!\d)", m.split("Subject:", 1)[1])
                if found:
                    return found.group(0)
        time.sleep(1)
    return ""


def sign_up(name, first, ip):
    email, password = f"{name}@example.com", secrets.token_urlsafe(12)
    body = {"email": email, "nickname": name, "password": password, "firstName": first, "preferredName": first, "consents": []}
    if os.environ.get("LEGAL_VERSION"):   # the text version the user was shown: without it the server asks for consent again
        body["legalVersion"] = os.environ["LEGAL_VERSION"]
    code, data = call("POST", "/api/user/register", body, ip=ip)
    if code == 400 and data.get("missingConsents"):   # the server names the consents it requires
        body["consents"] = data["missingConsents"]
        code, data = call("POST", "/api/user/register", body, ip=ip)
    need(f"sign-up {name}", code, bool(data.get("sessionToken")))
    token, mail_code = data["sessionToken"], code_for(email)
    need(f"e-mail code captured {name}", 200 if mail_code else 0)
    need(f"verify e-mail {name}", call("POST", "/api/user/verify-email", {"code": mail_code}, token, ip)[0])
    code, data = call("POST", "/api/user/login", {"email": email, "password": password}, ip=ip)
    need(f"sign-in {name}", code, bool(data.get("sessionToken")))
    return {"name": name, "token": data["sessionToken"], "ip": ip}


users = [sign_up("denizarkadas", "Deniz", "10.9.0.1"), sign_up("elifarkadas", "Elif", "10.9.0.2")]
if MODE == "check":
    a, b = users
    for path in ("/api/user/session", "/api/user/friend-requests", "/api/user/notifications"):
        need(path, call("GET", path, token=a["token"])[0])
    need("friend request", call("POST", "/api/user/friend-requests", {"toUsername": b["name"]}, a["token"])[0])
    code, data = call("GET", "/api/user/friend-requests", token=b["token"])
    need("friend request received", code, bool(data.get("received")))
    need("accept", call("POST", f"/api/user/friend-requests/{data['received'][0]['id']}/respond", {"action": "accept"}, b["token"])[0])
    need("message", call("POST", "/api/user/messages", {"toUsername": a["name"], "body": "Selam"}, b["token"])[0])
    # invitations of the "live" mode: shown here, never fatal
    print("INFO experience invitation", call("POST", "/api/user/planned-experiences", {"toUsername": b["name"], "title": "Deneme"}, a["token"])[0], flush=True)
    print("INFO partner request", call("POST", "/api/user/partner-requests", {"toUsername": b["name"]}, a["token"])[0], flush=True)
    sys.exit(0)

target, asked, greeted = sys.argv[3], False, set()
# Sent once each. Elif, as soon as she is a friend: two experience invitations and a partner request.
# Deniz: a friend request of his own, 4 minutes after the start (the server refuses it if they are friends already).
started = time.time()
todo = [(1, "/api/user/planned-experiences", {"toUsername": target, "title": "Sahilde yürüyüş"}, "elifarkadas"),
        (1, "/api/user/planned-experiences", {"toUsername": target, "title": "Müze gezisi"}, "elifarkadas"),
        (1, "/api/user/partner-requests", {"toUsername": target}, "elifarkadas"),
        (0, "/api/user/friend-requests", {"toUsername": target}, "")]
while True:
    time.sleep(20)
    if not asked:
        asked = call("POST", "/api/user/friend-requests", {"toUsername": target}, users[1]["token"], users[1]["ip"])[0] == 200
    for u in users:
        for r in call("GET", "/api/user/friend-requests", None, u["token"], u["ip"])[1].get("received", []):
            call("POST", f"/api/user/friend-requests/{r['id']}/respond", {"action": "accept"}, u["token"], u["ip"])
        # one hello each, as soon as they are friends (the server refuses it before)
        if u["name"] not in greeted and call("POST", "/api/user/messages", {"toUsername": target, "body": "Selam! Bugün ne yapıyorsun?"}, u["token"], u["ip"])[0] == 200:
            greeted.add(u["name"])
    left = []
    for who, path, body, friend in todo:
        ready = friend in greeted if friend else time.time() - started > 240
        if not (ready and call("POST", path, body, users[who]["token"], users[who]["ip"])[0] == 200):
            left.append((who, path, body, friend))
    todo = left

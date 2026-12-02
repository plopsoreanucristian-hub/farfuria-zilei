"""Trimite notificările Farfuria zilei la 12:00, 16:00 și 21:00, ora României."""
import base64, datetime, json, os, sys
from zoneinfo import ZoneInfo
from pywebpush import webpush, WebPushException

TZ = ZoneInfo("Europe/Bucharest")
now = datetime.datetime.now(TZ)
slot = (os.environ.get("SLOT") or "").strip()
if not slot:
    slot = {12: "12", 16: "16", 21: "21"}.get(now.hour, "")
if not slot:
    print(f"Ora locală {now:%H:%M}: nu e ora unei notificări.")
    sys.exit(0)

M = json.load(open(os.path.join(os.path.dirname(__file__), "..", "messages.json"), encoding="utf-8"))
codes = [c.strip() for c in os.environ.get("PUSH_CODES", "").split() if c.strip()]
if not codes:
    print("Nu există niciun cod de notificare (secretul PUSH_CODES e gol).")
    sys.exit(0)

with open("vapid.pem", "w") as f:
    f.write(os.environ["VAPID_PRIVATE"])

ok = 0
for code in codes:
    info = json.loads(base64.b64decode(code + "=" * (-len(code) % 4)).decode("utf-8"))
    start = datetime.date.fromisoformat(info.get("start") or now.date().isoformat())
    day = (now.date() - start).days + 1
    if slot == "12":
        body = M["12"]["zile"].get(str(day)) or M["12"]["rotatie"][day % len(M["12"]["rotatie"])]
        title = f"Ziua {day}" if day > 0 else "Farfuria zilei"
    elif slot == "16":
        body, title = M["16"][now.timetuple().tm_yday % len(M["16"])], "Gustarea de după-amiază"
    else:
        body, title = M["21"][now.timetuple().tm_yday % len(M["21"])], "Bucătăria se închide"
    try:
        webpush(subscription_info=info["s"], data=json.dumps({"title": title, "body": body, "tag": "farfuria-" + slot}, ensure_ascii=False),
                vapid_private_key="vapid.pem", vapid_claims={"sub": os.environ.get("VAPID_SUB", "mailto:noreply@example.com")}, ttl=3600)
        ok += 1
    except WebPushException as e:
        print("Eroare la trimitere:", getattr(e.response, "status_code", ""), e)
print(f"Trimise {ok} din {len(codes)} (slot {slot}, ora locală {now:%H:%M}).")

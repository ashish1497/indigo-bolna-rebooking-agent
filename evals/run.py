"""Checks the mock API returns what each eval case expects (data layer).
Voice behaviour is checked on real calls; see test_log.md. Run: python3 evals/run.py"""
import json, time, urllib.request, urllib.error, urllib.parse
B = "https://api-production-ace1b4c4.up.railway.app/v1/airline"
H = {"Authorization": "Bearer mesa-s1-uafqLy8JSJ9kAeUh", "Content-Type": "application/json"}
def call(method, path, q=None, body=None, headers=H):
    url = f"{B}/{path}" + ("?" + urllib.parse.urlencode(q) if q else "")
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=method, headers=headers)
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=10) as r: code, d = r.status, json.load(r)
    except urllib.error.HTTPError as e: code, d = e.code, json.load(e)
    return code, d, int((time.time() - t) * 1000)
cases = [
 ("1 happy verify", lambda: call("GET","bookings",{"pnr":"SB7K2P","last_name":"Sharma"}), lambda c,d: c==200 and d["status"]=="cancelled"),
 ("2 wrong name 404", lambda: call("GET","bookings",{"pnr":"SB7K2P","last_name":"Kumar"}), lambda c,d: c==404 and "passenger_name" not in d),
 ("4 lowercase pnr ok", lambda: call("GET","bookings",{"pnr":"sb7k2p","last_name":"sharma"}), lambda c,d: c==200),
 ("5 full option hidden in message", lambda: call("GET","alternatives",{"pnr":"SB8M4Q"}), lambda c,d: c==200 and "6E 223" not in d["message"] and "6E 225" in d["message"]),
 ("6 full option 409", lambda: call("POST","rebook",body={"pnr":"SB8M4Q","option_id":"OPT-1"}), lambda c,d: c==409 and d["available"]==["OPT-2"]),
 ("12 unknown pnr 404", lambda: call("GET","bookings",{"pnr":"SB0000","last_name":"Sharma"}), lambda c,d: c==404),
 ("13 wrong key 401", lambda: call("GET","bookings",{"pnr":"SB7K2P","last_name":"Sharma"},headers={"Authorization":"Bearer wrong"}), lambda c,d: c==401),
 ("x unknown option 404", lambda: call("POST","rebook",body={"pnr":"SB7K2P","option_id":"OPT-9"}), lambda c,d: c==404),
 ("x refund missing pnr 422", lambda: call("POST","refund",body={"x":1}), lambda c,d: c==422),
]
ok = 0; lat = []
for name, f, check in cases:
    c, d, ms = f(); p = check(c, d); ok += p; lat.append(ms)
    print(f"{'PASS' if p else 'FAIL'}  {name:34} {c}  {ms} ms")
lat.sort(); print(f"\n{ok}/{len(cases)} pass · API median {lat[len(lat)//2]} ms · worst {lat[-1]} ms")

#!/usr/bin/env python3
"""ElevenLabs TTS, replică cu replică. Cheia vine doar din ELEVENLABS_API_KEY.
  tts_eleven.py check [text_de_cautat]          fără credite: cheia, planul, vocile găsite
  tts_eleven.py gen lines.json out/ VOICE_ID    generează doar replicile care lipsesc sau s-au schimbat
lines.json: [{"id":"a1","text":"..."}]
"""
import hashlib, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request
API = "https://api.elevenlabs.io"
KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()
MODEL = os.environ.get("EL_MODEL") or "eleven_v4"
MAX = int(os.environ.get("EL_MAX_CHARS") or 12000)          # plafon pe rulare
ONLY = set((os.environ.get("EL_ONLY") or "").split())       # id-uri de refăcut


def call(path, body=None):
    r = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                               headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    for k in range(4):
        try:
            return urllib.request.urlopen(r, timeout=180).read()
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if e.code in (429, 500, 502, 503) and k < 3:
                time.sleep(5 * (k + 1)); continue
            raise SystemExit(f"ElevenLabs HTTP {e.code} la {path.split('?')[0]}: {msg}")


def check(q):
    for name, path in (("plan", "/v1/user/subscription"), ("modele", "/v1/models")):
        try:
            d = json.loads(call(path))
            if name == "plan":
                print("plan:", d.get("tier"), "| folosite:", d.get("character_count"), "din", d.get("character_limit"))
            else:
                print("modele:", ", ".join(m["model_id"] for m in d if m.get("can_do_text_to_speech")))
        except SystemExit as e:
            print(name, "->", e)
    for s in [x.strip() for x in q.split(",") if x.strip()]:
        try:
            d = json.loads(call("/v1/shared-voices?" + urllib.parse.urlencode({"search": s, "language": "ro", "page_size": 25})))
            for v in d.get("voices", []):
                print("voce:", v["name"], "| id", v["voice_id"], "|", v.get("gender"), v.get("age"), v.get("descriptive"), v.get("use_case"), "|", (v.get("description") or "")[:110], "| preaviz", v.get("notice_period"), "| tarif", v.get("rate"),
                      "| gratuit prin API:", v.get("free_users_allowed"))
        except SystemExit as e:
            print("voci ->", e)


def gen(lines, out, voice):
    L = json.loads(pathlib.Path(lines).read_text()); out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    man = out / "manifest.json"; M = json.loads(man.read_text()) if man.exists() else {}
    if len({l["id"] for l in L}) != len(L): raise SystemExit("id-uri duplicate")
    todo = []
    for l in L:
        vo = l.get("voice", voice); h = hashlib.sha256(f"{vo}|{MODEL}|{l['text']}".encode()).hexdigest()[:16]
        if l["id"] in ONLY or M.get(l["id"], {}).get("hash") != h or not (out / f"{l['id']}.mp3").exists():
            todo.append((l, h))
    n = sum(len(l["text"]) for l, _ in todo)
    print(f"{len(todo)} din {len(L)} replici, {n} caractere, plafon {MAX}")
    if n > MAX: raise SystemExit("Peste plafon: nu am generat nimic.")
    for l, h in todo:
        vo = l.get("voice", voice)
        a = call(f"/v1/text-to-speech/{urllib.parse.quote(vo)}?output_format=mp3_44100_128",
                 {"text": l["text"], "model_id": MODEL, "language_code": "ro"})
        (out / f"{l['id']}.mp3").write_bytes(a)
        M[l["id"]] = {"hash": h, "text": l["text"], "voice": vo, "model": MODEL}
        man.write_text(json.dumps(M, ensure_ascii=False, indent=1)); print("ok", l["id"], len(a) // 1024, "KB")


if __name__ == "__main__":
    if not KEY: raise SystemExit("Lipsește secretul ELEVENLABS_API_KEY în acest repo.")
    if sys.argv[1] == "check": check(sys.argv[2] if len(sys.argv) > 2 else "")
    else: gen(*sys.argv[2:5])

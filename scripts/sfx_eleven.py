"""python scripts/sfx_eleven.py sfx.json out/ : efecte ElevenLabs (sound-generation), doar cele care lipsesc"""
import json,os,sys,urllib.request,urllib.error,pathlib
o=pathlib.Path(sys.argv[2]);o.mkdir(parents=True,exist_ok=True)
for n,d,t in json.load(open(sys.argv[1])):
    f=o/f"{n}.mp3"
    if f.exists(): continue
    r=urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128",data=json.dumps({"text":t,"duration_seconds":d,"prompt_influence":0.5}).encode(),headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"].strip(),"Content-Type":"application/json"})
    try: f.write_bytes(urllib.request.urlopen(r,timeout=180).read());print("ok",n,flush=True)
    except urllib.error.HTTPError as e:
        print(n,e.code,e.read().decode()[:300],flush=True)
        if e.code in(401,403): sys.exit(1)

# Makes the spoken tutorials: every step of tut/tutorials.json, for every reken-maatje, in every language, with the
# voices chosen by Dominik and Lily (art/stemmen). Files already made are skipped, so it can be run again safely.
# The key is read from .env (never stored in the repo).
import json, pathlib, urllib.request, urllib.error, concurrent.futures as cf, time
here = pathlib.Path(__file__).parent
key = next(l.split("=", 1)[1].strip() for l in open(here.parent / ".env") if l.startswith("ELEVENLABS_API_KEY="))
BABY = "NXULMeDS5lFaxA5boYIl"      # Baby Jumper's own designed squeaky voice, for all languages
VOICES = {
 'nl': {'chica': '7qdUFMklKPaaAVMsBTBt', 'lucy': '6UGZSawYvSTRIMHxH2uW', 'cheeta': 'yO6w2xlECAQRFP6pX7Hw', 'jumper': '94W4cf0CMSgymY1uoRiX', 'tijger': '62klqbsYqbynbr66ypRt', 'babyjumper': BABY},
 'pl': {'chica': 'Bz1e1clEKwgN71Vx7cxj', 'lucy': '8EWWaNTDrqObI22Gvo1q', 'cheeta': '3U1eLgixPqHuRDH10Wyb', 'jumper': 'NacdHGUYR1k3M0FAbAia', 'tijger': 'o2xdfKUpc1Bwq7RchZuW', 'babyjumper': BABY},
 'sk': {'chica': 'xT8vKMZLI8RxWI3JZMPJ', 'lucy': '9Nd358gE1qQp0pDh8FgP', 'cheeta': 'azfErS4stIFaZiJsTHZo', 'jumper': '3K1lqsxxXFiTAXCO09Zv', 'tijger': 'd6IbhdqAKkXCCVuJjbie', 'babyjumper': BABY},
 'en': {'chica': 'ZF6FPAbjXT4488VcRRnw', 'lucy': 'tnSpp4vdxKPjI9w0GnoV', 'cheeta': 'r1KmysJdVYZjJCm4mL3b', 'jumper': 'Se2Vw1WbHmGbBbyWTuu4', 'tijger': 'G17SuINrv2H9FC6nvetn', 'babyjumper': BABY},
}
TUTS = json.loads((here / "tutorials.json").read_text())
jobs = [(L, b, vid, k, i, st["t"][L]) for L, d in VOICES.items() for b, vid in d.items() for k, T in TUTS.items() for i, st in enumerate(T["steps"])]
def make(job):
    L, b, vid, k, i, text = job
    f = here / L / b / f"{k}-{i}.mp3"
    if f.exists() and f.stat().st_size > 1000: return None
    f.parent.mkdir(parents=True, exist_ok=True)
    body = {"text": text, "model_id": "eleven_turbo_v2_5", "language_code": L,
            "voice_settings": {"stability": 0.45 if b != 'babyjumper' else 0.4, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True}}
    for attempt in range(4):
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_64", data=json.dumps(body).encode(),
                                     headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
        try: f.write_bytes(urllib.request.urlopen(req, timeout=90).read()); return None
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(5 * (attempt + 1)); continue
            return f"{L}/{b}/{k}-{i} HTTP {e.code} {e.read()[:160]!r}"
        except Exception as e: time.sleep(3); last = repr(e)
    return f"{L}/{b}/{k}-{i} failed"
bad = []
with cf.ThreadPoolExecutor(3) as pool:
    for n, r in enumerate(pool.map(make, jobs), 1):
        if r: bad.append(r); print(r, flush=True)
        if n % 96 == 0: print(f"{n}/{len(jobs)}", flush=True)
        if len(bad) > 5: print("stopping: too many errors"); pool.shutdown(cancel_futures=True); break
print("done", len(jobs), "errors", len(bad))

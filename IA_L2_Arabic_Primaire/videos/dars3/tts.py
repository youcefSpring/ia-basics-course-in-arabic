"""Synthesise each cue line with edge-tts, then stitch one WAV per scene with
pauses. Writes project/assets/voice/sNN.wav and timings.json
({scene: {"duration": s, "cues": {id: [start, end]}}}). Re-run is cached."""
import asyncio, hashlib, json, os, subprocess, sys
import edge_tts
from narration import SCENES

VOICE = os.environ.get("VOICE", "ar-SA-ZariyahNeural")
RATE = os.environ.get("RATE", "-10%")
PITCH = os.environ.get("PITCH", "+55Hz")
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, ".tts_cache")
OUT = os.path.join(HERE, "project", "assets", "voice")
LEAD, TAIL, SR = 0.6, 1.0, 48000
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", p]).decode())

async def synth(text, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return
    for attempt in range(4):
        try:
            await edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH).save(path + ".part")
            os.replace(path + ".part", path); return
        except Exception as e:
            print("retry", attempt, e, file=sys.stderr); await asyncio.sleep(2)
    raise SystemExit(f"TTS failed: {text}")

async def main():
    timings = {}
    for sid, lines in SCENES:
        t, cues = LEAD, {}
        silence = lambda s: f"anullsrc=r={SR}:cl=mono:d={s}"
        inputs = []
        def add_sil(s):
            inputs.extend(["-f", "lavfi", "-t", f"{s:.3f}", "-i", silence(s)])
        add_sil(LEAD)
        for i, (cid, text, pause) in enumerate(lines):
            mp3 = os.path.join(CACHE, f"{sid}_{cid}_{hashlib.md5((VOICE+RATE+PITCH+text).encode()).hexdigest()[:10]}.mp3")
            await synth(text, mp3)
            # trim edge-tts leading/trailing silence into a wav
            wav = mp3[:-4] + ".wav"
            if not os.path.exists(wav):
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-af",
                    "silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                    "-ar", str(SR), "-ac", "1", wav], check=True)
            d = dur(wav)
            cues[cid] = [round(t, 3), round(t + d, 3)]
            inputs.extend(["-i", wav]); t += d
            gap = pause if i < len(lines) - 1 else TAIL
            add_sil(gap); t += gap
        n = sum(1 for x in inputs if x == "-i")
        out = os.path.join(OUT, f"{sid}.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex",
            "".join(f"[{k}:a]" for k in range(n)) + f"concat=n={n}:v=0:a=1,"
            "loudnorm=I=-16:TP=-1.5:LRA=11[o]", "-map", "[o]", "-ar", str(SR), out], check=True)
        timings[sid] = {"duration": round(dur(out), 3), "cues": cues}
        print(sid, timings[sid]["duration"])
    with open(os.path.join(OUT, "timings.json"), "w") as f:
        json.dump(timings, f, ensure_ascii=False, indent=1)
    print("TOTAL", round(sum(v["duration"] for v in timings.values()), 1))

asyncio.run(main())

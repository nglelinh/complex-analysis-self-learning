"""Lồng tiếng tiếng Việt cho reel residue-3d bằng Gemini TTS (không dùng câu chỉ dẫn giọng đọc).

  source ~/.config/gemini/tts.env   # không in, không commit
  python vo_residue_3d.py synth     # thu từng nhịp -> media/vo_cache/residue-3d/seg_NN.wav, ghi vo_durations_residue_3d.json
  (render lại với độ dài thật: python make_residue_3d.py render && concat && stamps)
  python vo_residue_3d.py mux       # ghép track theo TIMESTAMPS và mux vào public/videos/reels/residue-3d.mp4
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.expanduser("~/teaching/skills/course-manim-voice/scripts"))
import vo_gemini as vg
from vo_scripts_residue_3d import PARTS, BEATS

CACHE = os.path.join(HERE, "media", "vo_cache", "residue-3d")
OUT = os.path.join(HERE, "..", "..", "public", "videos", "reels", "residue-3d.mp4")


def keys():
    return [(p, k) for p in PARTS for k in range(len(BEATS[p]))]


def synth():
    os.makedirs(CACHE, exist_ok=True)
    dur = {}
    for i, (p, k) in enumerate(keys()):
        wav = os.path.join(CACHE, f"seg_{i:02d}.wav")
        d, _m = vg.synth_segment(BEATS[p][k], wav, style_prompt="")
        dur[f"{p}_{k}"] = round(d, 2)
        print(i, p, k, round(d, 2), flush=True)
    json.dump(dur, open(os.path.join(HERE, "vo_durations_residue_3d.json"), "w"), indent=1)


def mux():
    import importlib, vo_scripts_residue_3d as vs
    importlib.reload(vs)
    idx = {pk: i for i, pk in enumerate(keys())}
    segs = [(os.path.join(CACHE, f"seg_{idx[(p, k)]:02d}.wav"), t) for t, p, k, _ in vs.TIMESTAMPS]
    total = vg.probe_duration(OUT)
    m4a = os.path.join(CACHE, "track.m4a")
    vg.build_vo_track(segs, total, m4a)
    tmp = os.path.join(CACHE, "muxed.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", OUT, "-i", m4a, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "80k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, OUT)
    print(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type:format=duration,size",
                                   "-of", "compact", OUT]).decode())


if __name__ == "__main__":
    {"synth": synth, "mux": mux}[sys.argv[1]]()

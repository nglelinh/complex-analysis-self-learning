"""Ghép reel residue_3d từ 7 phần và ghi mốc lời dẫn.

  python make_residue_3d.py render   # render 7 phần song song (mỗi phần một media_dir riêng)
  python make_residue_3d.py concat   # ghép + bloom + nén (crf 29, giữ dưới giới hạn 25 MiB/file của Cloudflare Pages) -> public/videos/reels/residue-3d.mp4
  python make_residue_3d.py stamps   # ghi TIMESTAMPS vào vo_scripts_residue_3d.py từ media/marks_*.json
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vo_scripts_residue_3d import PARTS, BEATS
MEDIA = os.environ.get("RES3D_MEDIA", "/tmp/rfull")
OUT = os.path.join(HERE, "..", "..", "public", "videos", "reels", "residue-3d.mp4")


def render():
    env = {k: v for k, v in os.environ.items() if k not in ("REEL_TEST", "REEL_FPS")}
    procs = [subprocess.Popen(["manim", "-qh", "--disable_caching", "--media_dir", f"{MEDIA}/{p}", "residue_3d.py", p],
                              cwd=HERE, env=env, stdout=open(f"/tmp/res3d_{p}.log", "w"), stderr=subprocess.STDOUT)
             for p in PARTS]
    for pr in procs:
        pr.wait()


def concat():
    from fx_glow import BLOOM_VF
    lst = f"{MEDIA}/list.txt"
    with open(lst, "w") as f:
        for p in PARTS:
            f.write(f"file '{MEDIA}/{p}/videos/residue_3d/1920p30/{p}.mp4'\n")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    f"{MEDIA}/raw.mp4"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{MEDIA}/raw.mp4", "-vf", BLOOM_VF + ",format=yuv420p",
                    "-c:v", "libx264", "-crf", "29", "-preset", "slow", "-tune", "animation", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", "-an", OUT], check=True)


def stamps():
    off, rows = 0.0, []
    for p in PARTS:
        d = json.load(open(os.path.join(HERE, "media", f"marks_residue_3d_{p}.json")))
        real = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                              "csv=p=0", f"{MEDIA}/{p}/videos/residue_3d/1920p30/{p}.mp4"]))
        k = real / d["dur"]    # đồng hồ trong scene hụt khoảng một khung mỗi lần play(): co giãn theo độ dài thật
        for m in d["marks"]:
            rows.append((round(off + m["t"] * k + 0.3, 2), p, m["k"], BEATS[p][m["k"]]))
        off += real
    path = os.path.join(HERE, "vo_scripts_residue_3d.py")
    s = open(path).read()
    body = "TIMESTAMPS = [\n" + "".join(f"    ({t}, {p!r}, {k}, {txt!r}),\n" for t, p, k, txt in rows) + "]\n"
    s = re.sub(r"TIMESTAMPS = \[.*?\]\n", lambda _: body, s, flags=re.S)
    s = re.sub(r"# Tổng thời lượng:.*\n", "", s)
    s += f"# Tổng thời lượng: {off:.2f} giây\n"
    open(path, "w").write(s)
    print("tổng", round(off, 2), "giây,", len(rows), "nhịp")


if __name__ == "__main__":
    {"render": render, "concat": concat, "stamps": stamps}[sys.argv[1]]()

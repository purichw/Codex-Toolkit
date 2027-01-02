#!/usr/bin/env python3
"""Render a new 3D submerged shot with the portable Before It Falls rig.

Requires Python 3.9+, a C++17 compiler, FFmpeg with libx264 and ffprobe.
No network, stock imagery, original project folder, or GPU runtime required.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import time

HERE = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(2**20), b""):
            h.update(b)
    return h.hexdigest()


def tool(*names):
    for name in names:
        variant = shutil.which(name)
        if variant:
            return os.path.abspath(variant)
    raise ValueError("missing " + " or ".join(names))


def inspect(path, ffprobe, w, h, n):
    streams = json.loads(sp.check_output([
        ffprobe, "-v", "error", "-count_frames", "-show_entries",
        "stream=codec_type,width,height,avg_frame_rate,nb_read_frames,duration_ts,time_base,color_space,codec_name",
        "-of", "json", str(path)
    ]))["streams"]
    require(len(streams) == 1, "unexpected tracks")
    v = streams[0]
    require(v["width"] == w and v["height"] == h and v["avg_frame_rate"] == "30/1",
            "raster or frame rate mismatch")
    require(int(v["nb_read_frames"]) == n and v["time_base"] == "1/30000"
            and int(v["duration_ts"]) == n * 1000, "incomplete or mistimed proof")
    require(v["color_space"] == "bt709" and v["codec_name"] == "h264", "encoding mismatch")
    return v


def run(a):
    start = time.monotonic()
    for key, lo, hi in [
        ("width", 160, 3840), ("frames", 1, 720), ("threads", 1, 64),
        ("spp", 1, 128), ("steps", 1, 8), ("start", 0, 120),
        ("speed", .125, 1), ("zoom", .6, 2), ("light_x", -14, 14),
        ("exposure", -4, 4), ("seed", 1, 2**32-1),
    ]:
        value = getattr(a, key)
        require(math.isfinite(value) and lo <= value <= hi, f"{key} must be in [{lo}, {hi}]")
    require(a.width % 32 == 0, "width must be divisible by 32 for even 16:9 dimensions")
    require(a.start + a.frames * a.speed <= 120.0000001,
            "the source interval must fit into 120 ticks. Lower --speed or --frames")
    w, h = a.width, a.width * 9 // 16
    compiler = tool("c++", "clang++", "g++")
    ffmpeg, ffprobe = tool("ffmpeg"), tool("ffprobe")
    require("libx264 " in sp.check_output([ffmpeg, "-v", "error", "-encoders"], text=True),
            "FFmpeg must include libx264")
    target = Path(a.output).expanduser()
    require(not os.path.lexists(target), "supply a new output directory")
    out = target.resolve()
    root = HERE.parents[1] if HERE.parent.name == "assets" else HERE
    require(root != out and root not in out.parents, "choose a working path outside the skill")
    require(out.parent.is_dir(), "create the parent working directory first")
    files = {p.name: digest(p) for p in sorted(HERE.iterdir())
             if p.suffix in (".cpp", ".hpp", ".inc", ".py")}
    out.mkdir(exist_ok=False)
    exe = out / "ocean-render"
    movie = out / "ocean.mp4"
    flags = ["-std=c++17", "-O3", "-pthread"]
    sp.run([compiler, *flags, str(HERE / "ocean.cpp"), "-o", str(exe)], cwd=out,
           env=dict(os.environ, TMPDIR=str(out)), check=True)
    compiled = time.monotonic() - start
    renderer = [str(exe), *map(str, [w, a.frames, a.threads, a.spp, a.start, a.speed,
                                    a.view, a.look, a.seed, a.light_x, a.zoom, a.exposure,
                                    a.steps, int(a.without_fish)])]
    encode = [
        ffmpeg, "-nostdin", "-v", "error", "-xerror", "-n", "-threads", "1",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{w}x{h}",
        "-framerate", "30", "-i", "pipe:0", "-an", "-filter_threads", "1",
        "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
        "-c:v", "libx264", "-threads", "1", "-preset", "fast", "-crf", "14",
        "-color_range", "tv", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-colorspace", "bt709", "-movie_timescale", "30000",
        "-video_track_timescale", "30000", "-movflags", "+faststart", str(movie)
    ]
    first = time.monotonic()
    t = first
    with (out / "frames.ndjson").open("x", encoding="utf-8") as journal:
        with sp.Popen(renderer, stdout=sp.PIPE, cwd=out) as scene:
            with sp.Popen(encode, stdin=sp.PIPE, cwd=out) as encoder:
                for i in range(a.frames):
                    pixels = scene.stdout.read(w*h*3)
                    require(len(pixels) == w*h*3, f"short frame at {i}")
                    encoder.stdin.write(pixels)
                    now = time.monotonic()
                    journal.write(json.dumps(dict(frame=i,
                        simulation_tick=round(a.start+(i+.5)*a.speed, 6),
                        elapsed_s=round(now-first, 6), frame_s=round(now-t, 6),
                        rgb_sha256=hashlib.sha256(pixels).hexdigest())) + "\n")
                    journal.flush()
                    t = now
                encoder.stdin.close()
                require(encoder.wait() == 0, "encoder returned an error")
            require(not scene.stdout.read(1) and scene.wait() == 0, "renderer returned an error")
    movie_meta = inspect(movie, ffprobe, w, h, a.frames)
    summary = dict(
        output=movie.name, parameters={k: v for k, v in vars(a).items() if k != "output"},
        movie=movie_meta, sha256=digest(movie), source_sha256=files,
        compiler=sp.check_output([compiler, "--version"], text=True).splitlines()[0],
        flags=flags, ffmpeg=sp.check_output([ffmpeg, "-version"], text=True).splitlines()[0],
        startup_compile_s=round(compiled, 3), total_s=round(time.monotonic()-start, 3))
    with (out / "manifest.json").open("x", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(movie)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", help="new directory outside the installed skill, existing parent")
    p.add_argument("--width", type=int, default=640, help="16:9 width, multiple of 32")
    p.add_argument("--frames", type=int, default=45, help="frame count at 30 fps")
    p.add_argument("--threads", type=int, default=2, help="renderer worker count")
    p.add_argument("--spp", type=int, default=2, help="spatial samples per shutter step")
    p.add_argument("--steps", type=int, default=1, help="shutter samples per frame, 1 to 8")
    p.add_argument("--start", type=float, default=0, help="start in 30 Hz simulation ticks")
    p.add_argument("--speed", type=float, default=1, help="ticks per frame, .125 to 1")
    p.add_argument("--view", choices=["drift", "lock", "portrait"], default="drift")
    p.add_argument("--zoom", type=float, default=1, help="focal length multiplier")
    p.add_argument("--look", choices=["jade", "glacier", "dusk"], default="jade")
    p.add_argument("--light-x", type=float, default=6, help="light aperture X in world metres")
    p.add_argument("--exposure", type=float, default=0, help="stops before the film curve")
    p.add_argument("--seed", type=int, default=417, help="initial positions of the school")
    p.add_argument("--without-fish", action="store_true", help="isolate the whale and light")
    run(p.parse_args())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, ArithmeticError, sp.SubprocessError) as exc:
        sys.exit("ocean: " + str(exc))

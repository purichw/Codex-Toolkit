#!/usr/bin/env python3
"""Budget a shot list or assemble a silent real-time proof from local moving footage.
No shell evaluation, downloads, duplicate-frame padding, file replacement or deletion.
"""
import argparse, json, math, os, re, statistics, subprocess as sp, sys
from fractions import Fraction
from pathlib import Path

def check(ok, why):
    if not ok:
        raise ValueError(why)

def number(n):
    check(type(n) in (float, int) and math.isfinite(n) and n >= 0, "expected nonnegative finite number")
    return n

def measured(shot, base):
    if "journal" not in shot:
        return [number(t) for t in shot.get("sample_s", [])]
    check("sample_s" not in shot, "choose a journal or sample_s")
    key = shot["key"]
    path = (base/shot["journal"]).resolve(strict=True)
    check(path.is_file(), "journal must be a regular file")
    obs, seen = [], set()
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        i = obj.get("frame", obj.get("i"))
        if i is None:  # file header and summary
            continue
        check(i not in seen and key in obj, f"duplicate frame or missing time field {key}, frame {i}")
        seen.add(i)
        obs.append(number(obj[key]))
    check(obs, "no timed frames in journal")
    cumulative = shot.get("cumulative", False)
    check(type(cumulative) is bool, "cumulative must be a boolean")
    if cumulative:
        check(all(a <= b for a, b in zip(obs, obs[1:])), "split restarted clocks into separate journals")
        obs = [b-a for a, b in zip([0]+obs, obs)]
    return obs

def plan(config, base):
    fps = Fraction(str(config["fps"]))
    check(fps > 0, "invalid frame rate")
    rows, names = [], set()
    cur = covered = unknown = retained = 0
    known = slow = 0.
    space = 0
    for s in config["shots"]:
        name, count = s["name"], s["frames"]
        check(isinstance(name, str) and name.strip() and name not in names, "missing or duplicate shot name")
        names.add(name)
        check(type(count) is int and count > 0, f"invalid frame count for {name}")
        reuse = s.get("reuse", False)
        check(type(reuse) is bool, "reuse must be a boolean")
        fixed = number(s.get("fixed_s", 0))
        samples = [] if reuse else measured(s, base)
        new = 0 if reuse else count
        rec = dict(name=name, start=cur, stop=cur+count, render_frames=new, samples=len(samples))
        if samples:
            avg = statistics.mean(samples)
            p90 = sorted(samples)[math.ceil(.9*len(samples))-1]
            rec.update(mean_s=round(avg, 4), p50_s=round(statistics.median(samples), 4),
                       p90_s=round(p90, 4), estimate_s=round(fixed+avg*new, 2))
            known += avg*new
            slow += p90*new
        elif new:
            rec["estimate_s"] = None
            unknown += new
        else:
            rec["estimate_s"] = fixed
        if new and "bytes_per_frame" in s:
            space += number(s["bytes_per_frame"])*new
            covered += new
        known += fixed
        slow += fixed
        retained += count-new
        rows.append(rec)
        cur += count
    check(rows, "empty shot list")
    return dict(fps=str(fps), frames=cur, duration_s=round(cur/float(fps), 6),
                reuse_frames=retained, render_frames=cur-retained, unpriced_frames=unknown,
                partial_serial_s=round(known, 2), serial_s=None if unknown else round(known, 2),
                slow_case_serial_s=None if unknown else round(slow, 2),
                storage_frames_covered=covered, storage_bytes=math.ceil(space), shots=rows)

def run(*a):
    return sp.check_output(list(a), text=True).strip()

def clip_inputs(shot, base, fps):
    path = (base/shot["source"]).resolve()
    first = shot.get("first", 0)
    check(type(first) is int and first >= 0, "first must be a zero-based frame or sequence number")
    pattern = re.fullmatch(r'([^%]*)%0([1-9])d([^%]*)', path.name)
    if pattern:
        prefix, width, suffix = pattern.groups()
        check(suffix.lower() in (".png", ".jpg", ".jpeg", ".tiff", ".exr"), "expected numbered image files")
        for i in range(first, first+shot["frames"]):
            item = path.parent/(prefix+str(i).zfill(int(width))+suffix)
            check(item.is_file(), f"missing frame {item}")
        return ["-framerate",str(fps),"-start_number",str(first),"-i",str(path)], 0
    check(path.is_file() and path.suffix.lower() in (".mp4",".mov",".mkv",".webm",".m4v",".avcstr"),
          "use a local movie or a numbered image sequence")
    info = json.loads(run("ffprobe","-v","error","-protocol_whitelist","file","-select_streams","v:0",
                          "-show_entries","stream=avg_frame_rate,r_frame_rate,nb_frames,color_transfer",
                          "-of","json",str(path)))["streams"][0]
    check(Fraction(info["avg_frame_rate"])==fps and Fraction(info["r_frame_rate"])==fps,
          f"conform source rate to {fps} explicitly first")
    check(info.get("color_transfer") not in ("smpte2084","arib-std-b67"),"apply the intended SDR transform first")
    if info.get("nb_frames"):
        check(int(info["nb_frames"])>=first+shot["frames"],f"source too short for {shot['name']}")
    return ["-i",str(path)], first

def proof(config, base, dest, size, threads=3):
    check(1 <= threads <= 256, "invalid thread count")
    summary = plan(config, base)
    fps = Fraction(str(config["fps"]))
    w, h = map(int, size.split("x"))
    check(min(w, h)>=16 and w%2==0 and h%2==0, "size needs positive even dimensions")
    check(dest=="-" or (dest.lower().endswith(".mp4") and not os.path.lexists(dest)),
          "use a fresh MP4 path or - for a Matroska pipe")
    cuts = [(s,*clip_inputs(s, base, fps)) for s in config["shots"]]
    common = ["ffmpeg","-nostdin","-nostats","-v","error","-xerror","-n","-threads",str(min(threads,2))]
    # Give MP4 edits and media an exact common tick even for short 1001-based cuts.
    clock = str(math.lcm(1000, fps.numerator))
    target = (["-f","matroska","pipe:1"] if dest=="-" else
              ["-movie_timescale",clock,"-video_track_timescale",clock,
               "-movflags","+faststart",str(Path(dest).resolve())])
    enc = common+["-f","rawvideo","-video_size",size,"-framerate",str(fps),"-pixel_format","yuv420p",
                  "-i","pipe:0","-an","-c:v","libx264","-threads",str(threads),"-preset","veryfast","-crf","16",
                  "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",*target]
    with sp.Popen(enc,stdin=sp.PIPE) as out:
        for s, inp, offset in cuts:
            effect = (f"trim=start_frame={offset}:end_frame={offset+s['frames']},setpts=PTS-STARTPTS,"
                      f"scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2:out_color_matrix=bt709,"
                      f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p")
            cmd = common+["-protocol_whitelist","file",*inp,"-map","0:v:0","-an","-filter_threads","1",
                          "-vf",effect,"-fps_mode","passthrough","-threads","1","-f","rawvideo","pipe:1"]
            with sp.Popen(cmd,stdout=sp.PIPE) as video:
                for i in range(s["frames"]):
                    frame=video.stdout.read(w*h*3//2)
                    check(len(frame)==w*h*3//2, f"missing image for {s['name']} at {i}")
                    out.stdin.write(frame)
                check(not video.stdout.read(1) and video.wait()==0,"decoder failed")
        out.stdin.close()
        check(out.wait()==0, "encoding failed")
    print(f"silent proof, {summary['frames']} frames at {fps}, {size}", file=sys.stderr)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",help="local JSON filename or - for stdin")
    p.add_argument("--proof",metavar="UNUSED.mp4",help="make silent proof, or - for stdout")
    p.add_argument("--size",default="960x540")
    p.add_argument("--threads",type=int,default=3,help="worker count per codec, not a system-wide cap")
    a=p.parse_args()
    if a.manifest=="-":
        config,base=json.load(sys.stdin),Path.cwd()
    else:
        path=Path(a.manifest).resolve(strict=True)
        config,base=json.loads(path.read_text()),path.parent
    if a.proof:
        proof(config,base,a.proof,a.size,a.threads)
    else:
        print(json.dumps(plan(config,base),ensure_ascii=False,indent=2))
if __name__=="__main__":
    try:
        main()
    except (IndexError, KeyError, TypeError, OSError, ValueError, ArithmeticError, sp.SubprocessError) as exc:
        sys.exit("shots: "+str(exc))

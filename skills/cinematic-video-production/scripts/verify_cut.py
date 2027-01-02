#!/usr/bin/env python3
"""Decode a local delivery. Compare decoded video outside half-open edit ranges.
Optional exact audio test checks the first audio stream, codec data and packet clocks.
"""
import argparse, hashlib, json, re, subprocess as sp, sys
from fractions import Fraction as F
from pathlib import Path

def require(flag, detail):
    if not flag:
        raise ValueError(detail)

def local(arg):
    require(arg!="-","provide a local file for repeatable reads. For a streamed proof pipe shots.py to ffprobe -v error -count_frames -show_streams -")
    p=Path(arg).resolve(strict=True)
    require(p.is_file() and p.suffix.lower() in (".mp4",".m4v",".mov",".mkv",".webm",".avcstr"),"local movie required")
    return str(p)

def probe(path, packets=False):
    cmd=["ffprobe","-v","error","-protocol_whitelist","file","-of","json","-show_data_hash","sha256"]
    if packets:
        cmd+=["-select_streams","a:0","-show_packets","-show_entries",
              "packet=pts,dts,duration,flags,data_hash:packet_side_data=side_data_type,skip_samples,discard_padding"]
    else:
        cmd+=["-show_streams","-show_entries",
              "stream=codec_name,codec_type,profile,width,height,avg_frame_rate,pix_fmt,color_space,color_primaries,color_transfer,color_range,time_base,sample_rate,channels,channel_layout,start_time,duration,duration_ts,nb_frames,extradata_hash"]
    return json.loads(sp.check_output([*cmd,path]))

def decode(path,threads=3):
    streams=probe(path)["streams"]
    vv=[s for s in streams if s["codec_type"]=="video"]
    aa=[s for s in streams if s["codec_type"]=="audio"]
    require(len(vv)==1 and len(aa)<=1,"provide a delivery with one video track and at most one audio track")
    v=vv[0]
    cmd=["ffmpeg","-nostdin","-v","error","-xerror","-protocol_whitelist","file","-threads",str(threads),"-i",path,
         "-map","0:v:0","-filter_threads","1","-threads:v","1","-fps_mode","passthrough",
         "-enc_time_base:v","demux","-f","framehash","-hash","sha256","-"]
    if aa:
        cmd+=["-map","0:a:0","-f","null","-"]
    frames=[]
    unit=None
    with sp.Popen(cmd,stdout=sp.PIPE,text=True) as proc:
        for line in proc.stdout:
            if line.startswith("#tb 0:"):
                unit=F(line.split(":",1)[1].strip())
            if line.startswith("#") or not line.strip():
                continue
            row=[col.strip() for col in line.split(",")]
            require(unit is not None and len(row)>=6 and row[0]=="0","unexpected framehash format")
            frames.append((int(row[2])*unit, int(row[3])*unit, row[5]))
        require(proc.wait()==0 and frames,"decode failure")
    if "nb_frames" in v:
        require(len(frames)==int(v["nb_frames"]),"decoded frame count disagrees with container")
    require(all(a[0]<b[0] for a,b in zip(frames,frames[1:])), "non-increasing video timestamps")
    return v, aa[0] if aa else None, frames

def packets(path):
    rows=probe(path,True)["packets"]
    require(rows and all(p.get("data_hash") and "pts" in p for p in rows),"missing audio packet evidence")
    return rows

def window(text):
    match=re.fullmatch(r"(\d+):(\d+)",text)
    if not match:
        raise argparse.ArgumentTypeError("use FIRST:STOP, excluding STOP")
    return tuple(map(int,match.groups()))

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("delivery")
    cli.add_argument("--source")
    cli.add_argument("--changed",action="append",type=window,default=[])
    cli.add_argument("--same-audio",action="store_true")
    cli.add_argument("--frames",type=int)
    cli.add_argument("--fps",type=F)
    cli.add_argument("--size")
    cli.add_argument("--threads",type=int,default=3,help="video decode worker count")
    a=cli.parse_args()
    require(a.source or not (a.same_audio or a.changed),"comparison requires --source")
    final=local(a.delivery)
    require(1<=a.threads<=256,"invalid thread count")
    v, audio, frames=decode(final,a.threads)
    count=len(frames)
    if a.frames is not None:
        require(count==a.frames,f"expected {a.frames} frames, got {count}")
    if a.size:
        require(f"{v['width']}x{v['height']}"==a.size,"frame dimensions changed")
    if a.fps is not None:
        require(a.fps>0,"fps must be positive")
        step=1/a.fps
        tol=F(v["time_base"])
        require(tol<=step,"timebase too coarse for requested cadence")
        require(all(abs(t-frames[0][0]-i*step)<tol for i,(t,d,x) in enumerate(frames)),"video presentation clock differs from requested CFR")
        if "duration_ts" in v:
            require(abs(int(v["duration_ts"])*tol-count*step)<tol,"video duration disagrees with requested CFR")
    result=dict(file=Path(final).name,video=v,audio=audio,frames=count,
                adjacent_equal=sum(l[2]==r[2] for l,r in zip(frames,frames[1:])),
                ordered_video_sha256=hashlib.sha256("\n".join(x[2]for x in frames).encode()).hexdigest())
    if audio and all("duration_ts" in s for s in [v,audio]):
        result["audio_duration_minus_video_s"]=float(int(audio["duration_ts"])*F(audio["time_base"])-int(v["duration_ts"])*F(v["time_base"]))
    if a.source:
        src=local(a.source)
        prior,old_audio,old=decode(src,a.threads)
        require(len(old)==count,"different overall frame counts")
        fields=("width","height","pix_fmt","color_space","color_range","color_primaries","color_transfer","start_time")
        require(all(prior.get(k)==v.get(k) for k in fields),"picture format, colour or start time changed")
        require(all(i[:2]==j[:2]for i,j in zip(old,frames)),"video PTS or frame durations changed")
        allowed=set()
        for left,right in a.changed:
            require(0<=left<right<=count,"invalid edit window")
            allowed.update(range(left,right))
        changed=[i for i,(x,y) in enumerate(zip(old,frames)) if x[2]!=y[2]]
        escaped=[i for i in changed if i not in allowed]
        require(not escaped,f"unexpected picture changes in {len(escaped)} frames, first {escaped[:12]}")
        result.update(source=Path(src).name,verified_unchanged_outside=count-len(allowed),
                      changed_range_count=len(allowed),different_frames=len(changed),
                      first_difference=changed[0] if changed else None,last_difference=changed[-1] if changed else None)
        if a.same_audio:
            require(old_audio and audio,"no audio stream to compare")
            require(old_audio==audio,"audio format, timestamps or codec configuration changed")
            refs=packets(src)
            require(packets(final)==refs,"audio payload, timestamp, flags or trim changed")
            result["same_audio_packets"]=len(refs)
    print(json.dumps(result,indent=2,ensure_ascii=False))
if __name__=="__main__":
    try:
        main()
    except (IndexError,KeyError,OSError,ValueError,ArithmeticError,sp.SubprocessError) as exc:
        sys.exit("verify_cut: "+str(exc))

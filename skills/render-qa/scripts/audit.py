#!/usr/bin/env python3
"""Decode and inspect one local video. Requires Python 3 and FFmpeg/ffprobe 6+."""
import argparse
import json
import math
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


def run(command):
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, errors="replace", stdin=subprocess.DEVNULL)
    if result.returncode:
        raise RuntimeError(result.stderr.strip()[-1200:] or "Media command failed")
    return result


def number(value):
    try:
        x = float(value)
        return x if math.isfinite(x) else None
    except (ValueError, TypeError):
        return None


def rate(text):
    try:
        return float(Fraction(text))
    except (ValueError, ZeroDivisionError, TypeError):
        return None


def contact(base, output, count, width, height):
    # Choose exact decoded frames, including the first and final images.
    n = min(count, 12)
    indices = [round(i * (count - 1) / max(1, n - 1)) for i in range(n)]
    select = "+".join(f"eq(n,{i})" for i in indices)
    w, h, cols = (220, 392, 6) if height > width else (360, 270, 4)
    cols = min(cols, n)
    grid = f"{cols}x{math.ceil(n / cols)}"
    # Fit display aspect ratio, including anamorphic pixels, within each cell.
    vf = (f"select='{select}',setpts=PTS-STARTPTS,showinfo,"
          f"scale=w='min({w},trunc({h}*dar/2)*2)':h='min({h},trunc({w}/dar/2)*2)',"
          f"setsar=1,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0x181818,"
          f"tile={grid}:nb_frames={n}:margin=4:padding=4:color=0x444444")
    command = base + ["-vf", vf, "-frames:v", "1", "-q:v", "2", "-update", "1", str(output)]
    log = run(command).stderr
    times = re.findall(r"Parsed_showinfo_.*?\bpts_time:\s*(\S+)", log)
    if not output.is_file() or len(times) != n:
        raise RuntimeError("Incomplete contact sheet")
    return {"file": output.name, "columns": cols, "frames_zero_based": indices,
            "seconds_row_major": [number(x) for x in times]}


def candidates(log, duration):
    black = [[number(s), number(e)] for s, e in re.findall(
        r"Parsed_blackdetect_.*?black_start:(\S+) black_end:(\S+)", log)]
    frozen = []
    for kind, timestamp in re.findall(
            r"Parsed_freezedetect_.*?freeze_(start|end):\s*(\S+)", log):
        if kind == "start":
            frozen.append([number(timestamp), duration])
        elif frozen:
            frozen[-1][1] = number(timestamp)
    return {"black_0.25s_or_longer": black, "freeze_0.75s_or_longer": frozen}


def inspect(args, report):
    local = ["-protocol_whitelist", "file,pipe", "-i", str(args.file.resolve())]
    probe = run(["ffprobe", "-v", "error"] + local +
                ["-show_streams", "-show_format", "-of", "json"])
    meta = json.loads(probe.stdout)
    videos = [s for s in meta["streams"] if s["codec_type"] == "video"
              and not s.get("disposition", {}).get("attached_pic")]
    tracks = [s for s in meta["streams"] if s["codec_type"] == "audio"]
    if not videos:
        raise ValueError("No video stream")
    video = videos[0]
    rotation = next((float(x["rotation"]) for x in video.get("side_data_list", [])
                     if "rotation" in x), 0)
    w, h = video["width"], video["height"]
    if abs(rotation) % 180 == 90:
        w, h = h, w
    fmt = meta["format"]
    duration = number(fmt.get("duration")) or number(video.get("duration"))
    video_duration = number(video.get("duration")) or duration
    fps = rate(video.get("avg_frame_rate")) or rate(video.get("r_frame_rate"))
    size = args.file.stat().st_size
    report.update(container=fmt.get("format_name"), bytes=size, duration_s=duration,
                  video={"size": f"{w}x{h}", "rotation_degrees": rotation,
                         "sar": video.get("sample_aspect_ratio"), "fps": fps,
                         "codec": video.get("codec_name"), "pixel_format": video.get("pix_fmt"),
                         "duration_s": video_duration}, audio_tracks=len(tracks))
    if tracks:
        report["audio"] = {key: tracks[0].get(key) for key in
                           ("codec_name", "channels", "sample_rate", "duration")}
    if len(videos) > 1 or len(tracks) > 1:
        report["scope"] = "Analyzed only the first video and first audio stream."

    base = ["ffmpeg", "-n", "-hide_banner", "-nostdin", "-nostats", "-xerror",
            "-loglevel", "info"] + local + ["-map", "0:V:0"]
    cmd = base + ["-vf", "setpts=PTS-STARTPTS,blackdetect=d=0.25,freezedetect=n=-55dB:d=0.75"]
    if tracks:
        cmd += ["-map", "0:a:0", "-af", "loudnorm=print_format=json"]
    result = run(cmd + ["-fps_mode", "passthrough", "-progress", "pipe:1", "-f", "null", "-"])
    frames = re.findall(r"^frame=\s*(\d+)", result.stdout, re.M)
    if not frames or int(frames[-1]) == 0:
        raise ValueError("No decoded frames")
    count = int(frames[-1])
    report["decoded_frames"] = count
    report["decode"] = "pass"
    failures = report["failures"]
    if video.get("nb_frames", "").isdigit() and int(video["nb_frames"]) != count:
        failures.append(f"Expected {video['nb_frames']} frames per container, decoded {count}")
    if args.expect_size and args.expect_size.lower() != f"{w}x{h}":
        failures.append(f"Expected {args.expect_size}, got {w}x{h}")
    if args.expect_duration is not None and (duration is None or
            abs(duration - args.expect_duration) > args.tolerance):
        failures.append(f"Expected {args.expect_duration}s +/- {args.tolerance}s, got {duration}")
    if args.expect_fps is not None and (not fps or abs(fps - args.expect_fps) > 0.01):
        failures.append(f"Expected {args.expect_fps} fps, got {fps}")
    if args.max_bytes is not None and size > args.max_bytes:
        failures.append(f"File exceeds {args.max_bytes} bytes")
    if args.audio == "none" and tracks:
        failures.append("Unexpected audio stream")
    if args.audio == "required" and not tracks:
        failures.append("Missing audio stream")
    report["review_intervals_s"] = candidates(result.stderr, video_duration)
    if tracks:
        block = re.search(r'\{\s*"input_i"[^{}]*\}', result.stderr)
        if not block:
            raise ValueError("Could not measure loudness")
        metrics = json.loads(block[0])
        report["audio"].update(integrated_lufs=number(metrics["input_i"]),
                               true_peak_dbtp=number(metrics["input_tp"]),
                               range_lu=number(metrics["input_lra"]))
        if number(metrics["input_tp"]) is None:
            report["audio"]["review"] = "No measurable peak, check for silence"
            if args.audio == "required":
                failures.append("Audio stream has no measurable peak")
    report["contact_sheet"] = contact(base, args.results / "contact-sheet.jpg", count, w, h)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("results", type=Path, help="New output directory")
    p.add_argument("--expect-size", help="Display pixel dimensions, e.g. 1080x1920")
    p.add_argument("--expect-duration", type=float, help="Container duration in seconds")
    p.add_argument("--tolerance", type=float, default=0.1, help="Duration tolerance, default 0.1s")
    p.add_argument("--expect-fps", type=float, help="Average fps, tolerance 0.01")
    p.add_argument("--max-bytes", type=int)
    p.add_argument("--audio", choices=["any", "required", "none"], default="any")
    args = p.parse_args()
    missing = [tool for tool in ("ffmpeg", "ffprobe") if not shutil.which(tool)]
    if missing:
        p.error(f"{' and '.join(missing)} not found. Install FFmpeg 6 or later, then run this again.")
    if not args.file.is_file():
        p.error("Input must be a local file")
    if args.expect_size and not re.fullmatch(r"[1-9]\d*[xX][1-9]\d*", args.expect_size):
        p.error("Expected dimensions such as 1920x1080")
    if any(v is not None and (not math.isfinite(v) or v < 0)
           for v in (args.expect_duration, args.expect_fps, args.tolerance, args.max_bytes)):
        p.error("Expected finite non-negative numbers")
    try:
        args.results.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        p.error(f"{args.results} already exists. Choose a new results directory.")
    except OSError as err:
        p.error(str(err))
    report = {"file": args.file.name, "decode": "unverified", "failures": []}
    try:
        inspect(args, report)
    except (OSError, RuntimeError, KeyError, ValueError) as err:
        report["failures"].append(str(err))
    report["technical_checks"] = "fail" if report["failures"] else "pass"
    output = json.dumps(report, indent=2, allow_nan=False)
    (args.results / "audit.json").write_text(output + "\n", encoding="utf-8")
    print(output)
    return int(bool(report["failures"]))


if __name__ == "__main__":
    sys.exit(main())

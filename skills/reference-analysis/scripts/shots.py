#!/usr/bin/env python3
"""Find candidate shot boundaries in a local video. Requires scenedetect 0.7.x and OpenCV."""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import statistics
import sys

# Limit FFmpeg-backed reads to local files, including media referenced by playlists.
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "protocol_whitelist;file"
try:
    import cv2
    import numpy as np
    import scenedetect as sd
except ImportError as missing:
    sys.exit(f"Shot detection needs {missing.name}, which this Python does not have. In a virtual "
             'environment run: python3 -m pip install "scenedetect>=0.7,<0.8" opencv-python numpy\n'
             "You can also skip this script and note the cuts by hand.")


def clock(seconds):
    minutes, ms = divmod(round(seconds * 1000), 60000)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{ms / 1000:06.3f}"


def sheet(video, rows, path):
    """Read midpoint frames in one forward pass to avoid keyframe seek errors."""
    canvas = None
    for i, row in enumerate(rows):
        target = row["sample_frame"]
        while int(video.get(cv2.CAP_PROP_POS_FRAMES)) < target:
            if not video.grab():
                raise RuntimeError(f"Could not reach frame {target}")
        ok, frame = video.read()
        if not ok:
            raise RuntimeError(f"Could not decode frame {target}")
        ih, iw = frame.shape[:2]
        if canvas is None:
            w, h, cols = (272, 432, 4) if ih > iw else (404, 248, 3)
            cols = min(cols, len(rows))
            canvas = np.full((math.ceil(len(rows) / cols) * (h + 64) + 8,
                              cols * (w + 8) + 8, 3), (30, 26, 25), dtype=np.uint8)
        scale = min(w / iw, h / ih)
        ow, oh = max(1, round(iw * scale)), max(1, round(ih * scale))
        x = 8 + (i % cols) * (w + 8)
        y = 8 + (i // cols) * (h + 64)
        left = x + (w - ow) // 2
        top = y + (h - oh) // 2
        canvas[top:top+oh, left:left+ow] = cv2.resize(
            frame, (ow, oh), interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
        lines = [f"#{row['shot']:03d}   {row['duration_s']:.2f}s",
                 f"{row['start']} - {row['end']}"]
        for line, dy, color in zip(lines, (22, 44), [(255, 255, 255), (192, 191, 188)]):
            cv2.putText(canvas, line, (x + 2, y + h + dy), cv2.FONT_HERSHEY_SIMPLEX,
                        0.48, color, 1, cv2.LINE_AA)
    if not cv2.imwrite(str(path), canvas, [cv2.IMWRITE_JPEG_QUALITY, 92]):
        raise RuntimeError(f"Could not write {path.name}")


def analyze(args):
    path = str(args.file.resolve())
    detector = sd.ContentDetector(threshold=args.threshold, min_scene_len=args.min_seconds)
    scenes = sd.detect(path, detector, start_in_scene=True, backend="opencv")
    if not scenes:
        raise RuntimeError("No usable frames")
    rows = []
    per_page = 12
    for i, (start, end) in enumerate(scenes):
        first, stop = start.frame_num, end.frame_num
        rows.append({"shot": i + 1, "start": clock(start.seconds), "end": clock(end.seconds),
                     "duration_s": round(end.seconds - start.seconds, 6),
                     "first_frame": first, "end_frame_exclusive": stop,
                     "sample_frame": (first + stop - 1) // 2,
                     "sheet": f"contact-sheet-{i // per_page + 1:03d}.jpg"})
    video = cv2.VideoCapture(path, cv2.CAP_FFMPEG)
    try:
        if not video.isOpened():
            raise RuntimeError("Unable to open video with OpenCV's FFmpeg backend")
        for offset in range(0, len(rows), per_page):
            sheet(video, rows[offset:offset + per_page], args.results / rows[offset]["sheet"])
    finally:
        video.release()
    with (args.results / "shots.csv").open("x", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = {"file": args.file.name, "scenedetect_version": sd.__version__,
               "threshold": args.threshold, "minimum_s": args.min_seconds,
               "candidate_shots": len(rows), "sheet_count": math.ceil(len(rows) / per_page),
               "median_shot_s": statistics.median(r["duration_s"] for r in rows),
               "timing": "Estimated from frame rate. Frames start at 0. End is exclusive."}
    (args.results / "shots.json").write_text(
        json.dumps({**summary, "shots": rows}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("results", type=Path, help="New output directory")
    p.add_argument("--threshold", type=float, default=27.0, help="Higher finds fewer cuts")
    p.add_argument("--min-seconds", type=float, default=0.2, help="Minimum shot duration")
    args = p.parse_args()
    if not args.file.is_file():
        p.error("Input must be a local video")
    if not all(math.isfinite(x) and x > 0 for x in [args.threshold, args.min_seconds]):
        p.error("Expected positive, finite detector parameters")
    try:
        args.results.mkdir(parents=True, exist_ok=False)
        analyze(args)
    except Exception as exc:
        sys.exit(f"Shot detection failed: {exc}")


if __name__ == "__main__":
    main()

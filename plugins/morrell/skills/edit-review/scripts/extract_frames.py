#!/usr/bin/env python3
"""Turn a video into contact sheets Claude can read.

Usage:
  python3 extract_frames.py VIDEO OUT_DIR [--every 2] [--width 1280]

Writes to OUT_DIR:
  frames/t_MM-SS.jpg   one frame per visual change (sampled every --every seconds)
  sheets/sheet_NNN.jpg 12 frames per sheet with the time stamped on each
  index.txt            which times are on which sheet, plus warnings
                       (black frames, long stretches with no visual change)

Needs ffmpeg (uses the system one, or installs imageio-ffmpeg) and Pillow.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile


def need(module, pip_name):
    try:
        return __import__(module)
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", pip_name], check=True)
        return __import__(module)


def ffmpeg_bin():
    found = shutil.which("ffmpeg")
    if found:
        return found
    iio = need("imageio_ffmpeg", "imageio-ffmpeg")
    return iio.get_ffmpeg_exe()


def duration_seconds(ff, video):
    out = subprocess.run([ff, "-hide_banner", "-i", video], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):(\d+(?:\.\d+)?)", out)
    if not m:
        sys.exit("Could not read the video's length. Is this a video file?\n" + out[-800:])
    h, mi, s = m.groups()
    return int(h) * 3600 + int(mi) * 60 + float(s)


def stamp(t):
    t = int(round(t))
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out_dir")
    ap.add_argument("--every", type=float, default=2.0, help="seconds between samples")
    ap.add_argument("--width", type=int, default=1280, help="width of saved frames")
    ap.add_argument("--keep-every", type=float, default=10.0,
                    help="always keep a frame at least this often, even with no change")
    a = ap.parse_args()

    need("PIL", "Pillow")
    from PIL import Image, ImageDraw, ImageStat, ImageChops

    ff = ffmpeg_bin()
    dur = duration_seconds(ff, a.video)
    frames_dir = os.path.join(a.out_dir, "frames")
    sheets_dir = os.path.join(a.out_dir, "sheets")
    for d in (frames_dir, sheets_dir):
        os.makedirs(d, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([ff, "-hide_banner", "-loglevel", "error", "-i", a.video,
                        "-vf", f"fps=1/{a.every},scale={a.width}:-2",
                        "-q:v", "3", os.path.join(tmp, "%06d.jpg")], check=True)
        raw = sorted(f for f in os.listdir(tmp) if f.endswith(".jpg"))
        kept, warnings = [], []
        def changed(a_img, b_img):
            """Share of pixels that changed clearly (catches small text, ignores noise)."""
            if b_img is None:
                return 1.0
            d = ImageChops.difference(a_img, b_img).point(lambda v: 255 if v > 30 else 0)
            return ImageStat.Stat(d).mean[0] / 255.0

        prev_small, kept_small, last_kept_t, still_since = None, None, -1e9, 0.0
        for i, name in enumerate(raw):
            t = i * a.every
            img = Image.open(os.path.join(tmp, name)).convert("RGB")
            small = img.convert("L").resize((480, 270))
            if ImageStat.Stat(small).mean[0] < 6:
                warnings.append(f"{stamp(t)} black frame")
            if prev_small is not None and changed(small, prev_small) < 0.0005:
                if t - still_since >= 15:
                    warnings.append(f"{stamp(still_since)}-{stamp(t)} picture did not change for "
                                    f"{int(t - still_since)}s (check for a frozen frame)")
                    still_since = t
            else:
                still_since = t
            if changed(small, kept_small) > 0.002 or t - last_kept_t >= a.keep_every:
                fname = f"t_{stamp(t).replace(':', '-')}.jpg"
                img.save(os.path.join(frames_dir, fname), quality=85)
                kept.append((t, fname, img))
                kept_small, last_kept_t = small, t
            prev_small = small

    cols, rows, cell_w = 3, 4, 640
    per = cols * rows
    lines = [f"Video: {a.video}", f"Length: {stamp(dur)}",
             f"Sampled every {a.every}s, kept {len(kept)} frames (one per visual change)", ""]
    for s in range(0, len(kept), per):
        chunk = kept[s:s + per]
        cell_h = int(cell_w * chunk[0][2].height / chunk[0][2].width)
        used_rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * cell_w, used_rows * (cell_h + 4)), "white")
        draw = ImageDraw.Draw(sheet)
        for j, (t, fname, img) in enumerate(chunk):
            x, y = (j % cols) * cell_w, (j // cols) * (cell_h + 4)
            sheet.paste(img.resize((cell_w, cell_h)), (x, y))
            label = stamp(t)
            draw.rectangle([x, y, x + 14 + 14 * len(label), y + 30], fill="black")
            draw.text((x + 6, y + 4), label, fill="yellow", font_size=22)
        n = s // per + 1
        sheet_name = f"sheet_{n:03d}.jpg"
        sheet.save(os.path.join(sheets_dir, sheet_name), quality=80)
        lines.append(f"{sheet_name}: {stamp(chunk[0][0])} to {stamp(chunk[-1][0])} "
                     f"({', '.join(f for _, f, _ in chunk)})")
    lines += ["", "Warnings:"] + (warnings or ["none"])
    with open(os.path.join(a.out_dir, "index.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write a time-stamped transcript of a video, so Claude can check what is said.

Usage:
  python3 transcribe.py VIDEO OUT_DIR [--model base]

Writes OUT_DIR/transcript.txt with one line per sentence: [M:SS] text
Runs on the computer's own CPU with faster-whisper (installed on first use).
A 20-minute video takes roughly 3 to 10 minutes with the base model.
If it cannot run, it says so and exits with code 2; the review carries on
with the script and the frames.
"""
import argparse
import os
import shutil
import subprocess
import sys


def stamp(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out_dir")
    ap.add_argument("--model", default="base")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "faster-whisper"])
        if r.returncode:
            print("Could not install faster-whisper; carry on without a transcript.")
            sys.exit(2)
        from faster_whisper import WhisperModel

    ff = shutil.which("ffmpeg")
    if not ff:
        try:
            import imageio_ffmpeg
        except ImportError:
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "imageio-ffmpeg"], check=True)
            import imageio_ffmpeg
        ff = imageio_ffmpeg.get_ffmpeg_exe()

    # Decode the audio with ffmpeg ourselves (16 kHz mono) and hand faster-whisper an array,
    # which avoids its own audio decoder (that breaks on some PyAV versions).
    import numpy as np
    pcm = subprocess.run([ff, "-hide_banner", "-loglevel", "error", "-i", a.video,
                          "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    try:
        model = WhisperModel(a.model, device="cpu", compute_type="int8")
        segments, _ = model.transcribe(audio, vad_filter=True)
        lines = [f"[{stamp(s.start)}] {s.text.strip()}" for s in segments]
    except Exception as e:  # model download blocked, out of memory, etc.
        print(f"Transcription failed ({e}); carry on without a transcript.")
        sys.exit(2)

    out = os.path.join(a.out_dir, "transcript.txt")
    with open(out, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"Wrote {len(lines)} lines to {out}")


if __name__ == "__main__":
    main()

"""Clean offline VieNeu-TTS (48000 Hz) dubbing helper for differential-geometry-self-learning reels.

- Uses tts.sample_rate (48000 Hz) directly so speech is never slowed/distorted.
- Zero atempo, zero sparse-track loudnorm, zero harsh sidechaincompress.
- Enforces >= 0.20s VTT gap and max_volume <= -0.3 dB.
"""
import importlib.util
import os
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

REELS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(REELS_DIR))
import ambient_bg

OUT_DIR = REELS_DIR.parent.parent / "public" / "videos" / "reels"


def load_segments(vo_py):
    spec = importlib.util.spec_from_file_location("vo_mod", vo_py)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "SEGMENTS", None) or getattr(mod, "VO_SEGMENTS")


def ffprobe_dur(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return float(out)


def fmt_vtt_time(sec):
    ms = int(round(sec * 1000))
    return f"{ms//3600000:02d}:{(ms%3600000)//60000:02d}:{(ms%60000)//1000:02d}.{ms%1000:03d}"


def clean_normalize_segment(wav, sr):
    pcm = np.asarray(wav, dtype=np.float64).flatten()
    if len(pcm) == 0:
        return pcm
    pcm = pcm - np.mean(pcm)
    nz = np.where(np.abs(pcm) > 0.004)[0]
    if len(nz) > 0:
        pcm = pcm[max(0, nz[0] - int(0.02 * sr)):min(len(pcm), nz[-1] + int(0.04 * sr))]
    peak = float(np.max(np.abs(pcm))) if len(pcm) > 0 else 0.0
    if peak > 1e-6:
        pcm = pcm * (0.82 / peak)
    fade_n = min(int(0.012 * sr), len(pcm) // 4)
    if fade_n > 0:
        pcm[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
        pcm[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return pcm


def audit_audio(mp4_path, vtt_path):
    cues = []
    for line in Path(vtt_path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\d\d:\d\d:\d\d\.\d+)\s+-->\s+(\d\d:\d\d:\d\d\.\d+)", line)
        if m:
            def _sec(ts):
                h, mn, s = ts.split(":")
                return int(h) * 3600 + int(mn) * 60 + float(s)
            cues.append((_sec(m.group(1)), _sec(m.group(2))))

    for i in range(len(cues) - 1):
        gap = cues[i + 1][0] - cues[i][1]
        if gap < 0.20:
            raise RuntimeError(f"Tight gap in {vtt_path}: seg {i+1}->{i+2} gap={gap:.2f}s")

    proc = subprocess.run(
        ["ffmpeg", "-i", str(mp4_path), "-af", "volumedetect", "-f", "null", "/dev/null"],
        capture_output=True, text=True, check=True,
    )
    m_max = re.search(r"max_volume:\s*([-\d.]+)\s*dB", proc.stderr)
    m_mean = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", proc.stderr)
    max_db = float(m_max.group(1)) if m_max else 0.0
    mean_db = float(m_mean.group(1)) if m_mean else -99.0
    if max_db > -0.3:
        raise RuntimeError(f"Audio clipping risk in {mp4_path}: max_volume={max_db} dB")
    print(f"AUDIT OK {mp4_path.name}: cues={len(cues)}, min_gap>=0.20s, mean={mean_db:.1f}dB, max={max_db:.1f}dB", flush=True)


def dub_one(tts, voice, slug, raw_mp4, vo_py):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    segs = load_segments(vo_py)
    vid_dur = ffprobe_dur(raw_mp4)
    sr = int(getattr(tts, "sample_rate", 48000))
    print(f"\n=== Dubbing {slug} (video={vid_dur:.2f}s, sr={sr}Hz, segments={len(segs)}) ===", flush=True)

    total_samples = int(round(vid_dur * sr)) + sr
    voice_buf = np.zeros(total_samples, dtype=np.float64)
    vtt_cues = []
    prev_end = 0.0

    for idx, seg in enumerate(segs, 1):
        t_start, text = (seg[0], seg[1]) if len(seg) == 2 else (seg[0], seg[2])
        eff_start = t_start if idx == 1 else max(t_start, prev_end + 0.35)
        raw_wav = tts.infer(text=text, voice=voice)
        pcm = clean_normalize_segment(raw_wav, sr)
        actual_dur = len(pcm) / sr
        if eff_start + actual_dur > vid_dur - 0.3:
            raise RuntimeError(f"Cue {idx} overflows video: {eff_start + actual_dur:.2f}s > {vid_dur:.2f}s")
        i0 = int(round(eff_start * sr))
        i1 = min(len(voice_buf), i0 + len(pcm))
        voice_buf[i0:i1] = pcm[:i1 - i0]
        eff_end = eff_start + actual_dur
        vtt_cues.append((eff_start, eff_end, text))
        prev_end = eff_end
        print(f"  Cue {idx:02d}: {eff_start:6.2f}s -> {eff_end:6.2f}s ({actual_dur:.2f}s)", flush=True)

    vo_mono = f"/tmp/vo_{slug}_mono.wav"
    vo_stereo = f"/tmp/vo_{slug}_stereo.wav"
    amb_wav = f"/tmp/vo_{slug}_amb.wav"

    pcm16 = np.clip(voice_buf[:int(round(vid_dur * sr))] * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(vo_mono, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())

    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vo_mono, "-ar", "44100", "-ac", "2", vo_stereo], check=True)
    ambient_bg.make_ambient_wav(amb_wav, vid_dur, sr=44100)

    out_mp4 = OUT_DIR / f"{slug}.mp4"
    out_vtt = OUT_DIR / f"{slug}.vtt"

    fade_out_st = max(0.5, vid_dur - 2.5)
    fc = (
        "[1:a]volume=1.0[vo];"
        f"[2:a]volume=-22dB,afade=t=in:st=0:d=2.0,afade=t=out:st={fade_out_st:.2f}:d=2.5[bg];"
        "[vo][bg]amix=inputs=2:duration=first:normalize=0[aout]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(raw_mp4),
        "-i", vo_stereo,
        "-i", amb_wav,
        "-filter_complex", fc,
        "-map", "0:v:0",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "256k", "-ar", "44100", "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        str(out_mp4),
    ], check=True)

    for f in (vo_mono, vo_stereo, amb_wav):
        if os.path.exists(f):
            os.remove(f)

    vtt_lines = ["WEBVTT", ""]
    for idx, (s, e, txt) in enumerate(vtt_cues, 1):
        vtt_lines += [str(idx), f"{fmt_vtt_time(s)} --> {fmt_vtt_time(e)}", txt, ""]
    out_vtt.write_text("\n".join(vtt_lines), encoding="utf-8")

    audit_audio(out_mp4, out_vtt)
    print(f"DONE {slug}: {out_mp4} ({ffprobe_dur(out_mp4):.2f}s) + VTT", flush=True)

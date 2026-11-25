"""
build_audio.py — Generate voice-over narration WAVs and a soft programmatic ambient pad.

Each scene's narration is split into numbered beats so Manim animations can
read `audio/timings.json` and sync every visual step to the exact spoken duration.
"""

import json
import subprocess
import wave
from pathlib import Path
import numpy as np

from config import AUDIO_DIR, SAMPLE_RATE, TIMINGS_FILE, TTS_RATE, TTS_VOICE

# (beat_text, post_beat_pause_seconds)
SCENES_NARRATION = {
    "scene_01": [
        (
            "Welcome to this visual introduction to single-variable functions and graphs.",
            1.0,
        ),
        (
            "How can a single mathematical rule turn every number into exactly one other number, and how can we see that rule all at once?",
            1.2,
        ),
        (
            "Think of a function as a deterministic machine. Drop in an input like three, the rule x squared minus four x plus three runs, and out comes zero.",
            1.2,
        ),
        (
            "Not every curve is a function. On a circle or sideways parabola, one input hits two different outputs, failing the vertical line test.",
            1.4,
        ),
    ],
    "scene_02": [
        (
            "Formally, a function f assigns each input x in the domain to exactly one output f of x. One input never splits into two outputs.",
            1.3,
        ),
        (
            "Let us lock in the key notation: x is the input, f of x is the output, the domain is all allowed inputs, the range is all achieved outputs, and the graph is the set of all points x, f of x.",
            1.3,
        ),
        (
            "By the end of this video, you will be able to explain how a function maps inputs to outputs, and read its graph to find domain, range, intercepts, vertex, symmetry, and increasing or decreasing behaviour.",
            1.5,
        ),
    ],
    "scene_03": [
        (
            "Let us build the graph of f of x equals x squared minus four x plus three from scratch, starting with a blue x-axis for inputs, an orange vertical axis for outputs, and an input-output table.",
            2.2,
        ),
        (
            "Watch each input slide along the x-axis, compute its output, and land at x, f of x: minus one gives eight, zero gives three, one gives zero, two gives minus one, three gives zero, four gives three, and five gives eight.",
            3.5,
        ),
        (
            "Connecting all possible real inputs forms a smooth yellow parabola. As the green tracker slides across x, the live readout updates f of x at every instant.",
            3.0,
        ),
        (
            "Now sweep a vertical line from left to right. It crosses the parabola at most once everywhere, confirming visually that this curve is a true function.",
            2.4,
        ),
    ],
    "scene_04": [
        (
            "Now let us extract every key feature algebraically from f of x equals x squared minus four x plus three. First, factor into x minus one times x minus three, which gives the roots at x equals one and x equals three.",
            2.8,
        ),
        (
            "Next, set x equal to zero for the y-intercept. Zero squared minus four times zero plus three gives three, so the curve crosses the vertical axis at zero, three.",
            2.5,
        ),
        (
            "To find the turning point, complete the square. Group x squared minus four x, add and subtract four, and rewrite as x minus two squared minus one. Because a square is never negative, the vertex is a minimum at two, minus one.",
            3.2,
        ),
        (
            "Notice the vertical line x equals two. Replacing x with two minus t or two plus t gives the exact same value t squared minus one, pairing one with three at height zero, and zero with four at height three.",
            3.0,
        ),
        (
            "Because any real number can be squared, the domain is minus infinity to infinity. Since the lowest output is minus one, the range is closed minus one to infinity.",
            2.5,
        ),
    ],
    "scene_05": [
        (
            "Let us tie the algebra back to geometry. To the left of x equals two, the curve slopes downward, decreasing on minus infinity to two. To the right, it climbs, increasing on two to infinity, with a global minimum of minus one and no maximum.",
            2.8,
        ),
        (
            "Projecting the curve onto the axes reveals the full picture: the entire blue x-axis is covered by the domain, while the orange y-axis is covered from minus one upward for the range.",
            2.8,
        ),
        (
            "That answers our opening question: a single algebraic rule maps every number to one output, and its graph lets us read the entire behaviour in one glance.",
            2.4,
        ),
    ],
    "scene_06": [
        (
            "Three core takeaways: first, a function maps each input to a unique output; second, its graph is the collection of all points x, f of x; third, intercepts, vertex, symmetry, domain, range, and monotonicity all live on that graph.",
            2.8,
        ),
        (
            "Thank you for watching. References, programmatic music credit, and AI assistance disclosure are shown on screen for your review.",
            3.5,
        ),
    ],
}


def wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return frames / float(rate)


def write_silence_wav(path: Path, duration_sec: float, sample_rate: int = SAMPLE_RATE) -> None:
    n_samples = int(round(duration_sec * sample_rate))
    samples = np.zeros(n_samples, dtype=np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(samples.tobytes())


def concat_wavs(wav_paths: list[Path], out_path: Path) -> None:
    all_bytes = bytearray()
    for p in wav_paths:
        with wave.open(str(p), "rb") as wf:
            all_bytes.extend(wf.readframes(wf.getnframes()))
    with wave.open(str(out_path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(SAMPLE_RATE)
        out.writeframes(bytes(all_bytes))


def synthesize_ambient_pad(out_path: Path, total_duration: float) -> None:
    """Synthesize a gentle, non-intrusive ambient pad chord progression using numpy."""
    t = np.linspace(0, total_duration, int(SAMPLE_RATE * total_duration), endpoint=False)
    # Soft warm pad frequencies: C3, G3, B3, D4, E4
    freqs = [130.81, 196.00, 246.94, 293.66, 329.63]
    signal = np.zeros_like(t)
    for idx, f in enumerate(freqs):
        # Slow LFO modulation so the pad breathes gently
        lfo = 0.65 + 0.35 * np.sin(2 * np.pi * (0.06 + 0.015 * idx) * t + idx)
        signal += lfo * np.sin(2 * np.pi * f * t)
    signal /= len(freqs)

    # Smooth 2-second fade-in and 3-second fade-out
    fade_in = min(int(2.0 * SAMPLE_RATE), len(signal) // 4)
    fade_out = min(int(3.0 * SAMPLE_RATE), len(signal) // 4)
    signal[:fade_in] *= np.linspace(0.0, 1.0, fade_in)
    signal[-fade_out:] *= np.linspace(1.0, 0.0, fade_out)

    pcm = np.int16(np.clip(signal * 0.4, -1.0, 1.0) * 32767)
    with wave.open(str(out_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def main() -> None:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    timings = {}
    total_video_sec = 0.0

    for scene_key, beats in SCENES_NARRATION.items():
        scene_beats = []
        scene_parts: list[Path] = []
        scene_total = 0.0

        for idx, (text, pause) in enumerate(beats, start=1):
            aiff_path = AUDIO_DIR / f"{scene_key}_beat_{idx:02d}.aiff"
            wav_path = AUDIO_DIR / f"{scene_key}_beat_{idx:02d}.wav"
            pause_path = AUDIO_DIR / f"{scene_key}_pause_{idx:02d}.wav"

            subprocess.run(
                ["say", "-v", TTS_VOICE, "-r", str(TTS_RATE), "-o", str(aiff_path), text],
                check=True,
            )
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-i",
                    str(aiff_path),
                    "-ar",
                    str(SAMPLE_RATE),
                    "-ac",
                    "1",
                    str(wav_path),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            aiff_path.unlink(missing_ok=True)

            dur = wav_duration(wav_path)
            write_silence_wav(pause_path, pause)
            scene_parts.extend([wav_path, pause_path])
            scene_beats.append({"duration": round(dur, 3), "pause": pause, "text": text})
            scene_total += dur + pause

        scene_wav = AUDIO_DIR / f"{scene_key}_narration.wav"
        concat_wavs(scene_parts, scene_wav)
        timings[scene_key] = scene_beats
        total_video_sec += scene_total
        print(f"{scene_key}: {len(beats)} beats, total = {scene_total:.2f} s")

    TIMINGS_FILE.write_text(json.dumps(timings, indent=2), encoding="utf-8")
    pad_path = AUDIO_DIR / "ambient_pad.wav"
    synthesize_ambient_pad(pad_path, total_video_sec + 5.0)
    print(f"Total narration duration: {total_video_sec:.2f} s ({total_video_sec/60:.2f} min)")
    print(f"Wrote timings to {TIMINGS_FILE} and ambient pad to {pad_path}")


if __name__ == "__main__":
    main()

"""
main.py — End-to-end build pipeline for the M3 Animation Video.

Usage:
  python3 main.py --quality preview   # Fast 480p15 preview render & mux
  python3 main.py --quality final     # Full 1920x1080 30fps H.264 + AAC final MP4
"""

import argparse
import subprocess
import sys
from pathlib import Path

from config import AUDIO_DIR, CODE_DIR, FINAL_VIDEO_NAME, MUSIC_VOLUME_DB, REPO_DIR

SCENES = [
    ("scene_01_hook.py", "Scene01Hook", "scene_01"),
    ("scene_02_concept.py", "Scene02Concept", "scene_02"),
    ("scene_03_intuition.py", "Scene03Intuition", "scene_03"),
    ("scene_04_worked_example.py", "Scene04WorkedExample", "scene_04"),
    ("scene_05_interpretation.py", "Scene05Interpretation", "scene_05"),
    ("scene_06_summary.py", "Scene06Summary", "scene_06"),
]


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def render_scene(script_name: str, class_name: str, quality: str, media_dir: Path) -> Path:
    script_path = CODE_DIR / script_name
    if quality == "final":
        cmd = [
            "manim",
            "-qh",
            "--fps",
            "30",
            "--resolution",
            "1920,1080",
            "--media_dir",
            str(media_dir),
            str(script_path),
            class_name,
        ]
        res_dir = "1080p30"
    else:
        cmd = [
            "manim",
            "-ql",
            "--media_dir",
            str(media_dir),
            str(script_path),
            class_name,
        ]
        res_dir = "480p15"

    print(f"[RENDER] {class_name} ({quality})...")
    subprocess.run(cmd, check=True, cwd=str(CODE_DIR))
    video_path = media_dir / "videos" / script_path.stem / res_dir / f"{class_name}.mp4"
    if not video_path.exists():
        raise FileNotFoundError(f"Expected rendered video not found: {video_path}")
    return video_path


def mux_scene_audio(video_path: Path, narration_wav: Path, out_path: Path) -> None:
    vid_dur = probe_duration(video_path)
    # Pad/trim narration to match exact video duration so concat stays frame-synced
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(video_path),
            "-i",
            str(narration_wav),
            "-filter_complex",
            f"[1:a]apad,atrim=0:{vid_dur:.4f}[aout]",
            "-map",
            "0:v:0",
            "-map",
            "[aout]",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            str(out_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quality", choices=["preview", "final"], default="final")
    parser.add_argument("--with-voiceover", action="store_true", help="Include AI TTS voiceover (disabled by default)")
    parser.add_argument("--no-music", action="store_true")
    args = parser.parse_args()

    media_dir = CODE_DIR / "media"
    build_dir = media_dir / f"build_{args.quality}"
    build_dir.mkdir(parents=True, exist_ok=True)

    scene_clips: list[Path] = []
    for script_name, class_name, key in SCENES:
        raw_vid = render_scene(script_name, class_name, args.quality, media_dir)
        if args.with_voiceover:
            narration_wav = AUDIO_DIR / f"{key}_narration.wav"
            if not narration_wav.exists():
                raise FileNotFoundError(f"Missing {narration_wav}. Run build_audio.py first.")
            muxed_path = build_dir / f"{key}_muxed.mp4"
            mux_scene_audio(raw_vid, narration_wav, muxed_path)
            scene_clips.append(muxed_path)
        else:
            scene_clips.append(raw_vid)

    concat_list = build_dir / "concat.txt"
    concat_list.write_text(
        "\n".join(f"file '{p.resolve()}'" for p in scene_clips) + "\n",
        encoding="utf-8",
    )

    concat_mp4 = build_dir / "concat_base.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_list),
            "-c",
            "copy",
            str(concat_mp4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    final_out = REPO_DIR / (
        FINAL_VIDEO_NAME if args.quality == "final" else "preview_lowres.mp4"
    )
    pad_wav = AUDIO_DIR / "ambient_pad.wav"
    total_dur = probe_duration(concat_mp4)

    if not args.no_music and pad_wav.exists() and args.with_voiceover:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(concat_mp4),
                "-i",
                str(pad_wav),
                "-filter_complex",
                f"[1:a]volume={MUSIC_VOLUME_DB}dB,atrim=0:{total_dur:.4f}[bg];"
                f"[0:a][bg]amix=inputs=2:duration=first:dropout_transition=2[aout]",
                "-map",
                "0:v:0",
                "-map",
                "[aout]",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                str(final_out),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    elif not args.no_music and pad_wav.exists():
        # Music-only track (no AI voiceover)
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(concat_mp4),
                "-i",
                str(pad_wav),
                "-filter_complex",
                f"[1:a]volume=-14dB,atrim=0:{total_dur:.4f}[aout]",
                "-map",
                "0:v:0",
                "-map",
                "[aout]",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                str(final_out),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(concat_mp4),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                str(final_out),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    final_dur = probe_duration(final_out)
    print(f"[DONE] {final_out} ({final_dur:.2f} s = {final_dur/60:.2f} min)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

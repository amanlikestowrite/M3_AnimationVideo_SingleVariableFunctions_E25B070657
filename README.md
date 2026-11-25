# Single-Variable Functions & Graphs — M3 Internal Assessment (Animation Video)

**Student:** Aman Sharma  
**URN:** `E52B070657`  
**Course:** Linear Algebra and Calculus (M3) • Project Option 1: Animation Video

---

## Concept & Learning Objective

**Concept:** Single-variable functions & graphs — explaining input-output mapping, graph behaviour, and key features through one worked example:

$$f(x) = x^2 - 4x + 3 = (x - 1)(x - 3) = (x - 2)^2 - 1$$

**Learning Objective:**  
> *"By the end of this video, the viewer will be able to explain how a function maps inputs to outputs, and read its graph to find domain, range, intercepts, vertex, symmetry, and increasing/decreasing behaviour."*

---

## Repository Contents

- `M3_AnimationVideo_SingleVariableFunctions_E52B070657_Video.mp4` — Final 1080p (1920×1080, 30 fps, H.264 + AAC) animation video with programmatic ambient background pad (no AI voiceover; see `narration_script.md` for live narration / custom recording).
- `Storyboard_SingleVariableFunctions.pdf` — 6-scene storyboard table + learning objective.
- `narration_script.md` — Complete scene-by-scene narration script with approximate timestamps.
- `M3_AnimationVideo_SingleVariableFunctions_E52B070657_Code/`
  - `config.py` — Student metadata, colour palette, typography, worked-example constants, and TTS settings.
  - `helpers.py` — Reusable Manim builders (`build_function_machine`, `build_coordinate_axes`, `sync_wait`, etc.).
  - `verify_math.py` — SymPy script verifying factoring, completing the square, table values, roots, y-intercept, vertex, symmetry, domain/range, and monotonicity.
  - `build_audio.py` — Generates per-beat voice-over WAVs, `audio/timings.json`, and the programmatic NumPy ambient pad.
  - `scene_01_hook.py` … `scene_06_summary.py` — Heavily commented Manim scenes (one `Scene` class per file).
  - `main.py` — End-to-end render, audio-mux, concatenation, and final H.264/AAC encoding script.
  - `generate_storyboard.py` — Script that builds `Storyboard_SingleVariableFunctions.pdf`.
  - `requirements.txt` — Python dependencies.

---

## How to Install & Render

### Prerequisites
- Python 3.10+
- `ffmpeg` and `ffprobe` (e.g., `brew install ffmpeg`)
- Cairo / Pango (installed automatically with `manim` on macOS via Homebrew)
- **LaTeX note:** LaTeX (`pdflatex` / TeX Live) was not installed in the build environment, so all equations and labels use Manim `Text()` with crisp sans-serif typography (`Helvetica Neue`) and Unicode mathematical symbols (`²`, `−`, `∞`, `→`, `∈`, `⇒`, `≥`).

### Exact Commands
```bash
cd M3_AnimationVideo_SingleVariableFunctions_E52B070657_Code
pip install -r requirements.txt

# 1. Verify all mathematics with SymPy
python3 verify_math.py

# 2. Generate voice-over narration & programmatic ambient pad
python3 build_audio.py

# 3. Render preview (fast 480p15)
python3 main.py --quality preview

# 4. Render final 1080p (1920x1080, 30fps, H.264 + AAC)
python3 main.py --quality final
```

---

## Tools Used, Music Credit & AI Disclosure

- **Animation & Math:** Manim Community Edition (`v0.22.1`), SymPy, NumPy, ReportLab, FFmpeg.
- **Music Credit:** Ambient background pad synthesized programmatically using NumPy (`audio/ambient_pad.wav`) and mixed at `-14 dB` (no AI voiceover).
- **AI Disclosure:** Script, narration text, and Manim code were generated with AI assistance (**Google Antigravity**); all mathematics verified with **SymPy** (`verify_math.py`) and by hand.

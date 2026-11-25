"""
config.py — Central configuration for the M3 Animation Video project.

All student metadata, colour palette, typography settings, worked-example
constants, and timing helpers live here so every scene stays consistent.
"""

from pathlib import Path

# === Student & Course Metadata ===
STUDENT_NAME = "Aman Sharma"
STUDENT_ID = "E25B070657"
CONCEPT_TITLE = "Single-variable functions & graphs"
COURSE_NAME = "Linear Algebra and Calculus (M3)"
PROJECT_TITLE = "M3 Internal Assessment • Project Option 1"

LEARNING_OBJECTIVE = (
    "By the end of this video, the viewer will be able to explain how a function "
    "maps inputs to outputs, and read its graph to find domain, range, "
    "intercepts, vertex, symmetry, and increasing/decreasing behaviour."
)

# === Paths ===
CODE_DIR = Path(__file__).resolve().parent
REPO_DIR = CODE_DIR.parent
AUDIO_DIR = CODE_DIR / "audio"
TIMINGS_FILE = AUDIO_DIR / "timings.json"
FINAL_VIDEO_NAME = f"M3_AnimationVideo_SingleVariableFunctions_{STUDENT_ID}_Video.mp4"

# === Visual Theme (Clean Dark Slate) ===
BG_COLOR = "#0F172A"          # Deep slate background
PANEL_BG = "#1E293B"          # Card / machine box fill
PANEL_BORDER = "#475569"      # Subtle slate border

TEXT_PRIMARY = "#F8FAFC"      # Crisp off-white
TEXT_MUTED = "#CBD5E1"        # Secondary label grey

# Consistent Mathematical Colour Coding
COLOR_INPUT = "#38BDF8"       # Blue: input x
COLOR_OUTPUT = "#FB923C"      # Orange: output f(x)
COLOR_GRAPH = "#FACC15"       # Yellow: function curve y = f(x)
COLOR_HIGHLIGHT = "#4ADE80"   # Green: valid / vertex / key highlight
COLOR_ALERT = "#F87171"       # Coral red: non-function / decreasing / warning
COLOR_SYMMETRY = "#C084FC"    # Lavender: axis of symmetry & mirror pairs
COLOR_INC = "#4ADE80"         # Green: increasing region
COLOR_DEC = "#F472B6"         # Pink/magenta: decreasing region

# === Typography ===
FONT_FAMILY = "Helvetica Neue"
TITLE_SIZE = 38
SUBTITLE_SIZE = 28
BODY_SIZE = 24
SMALL_SIZE = 20
MATH_SIZE = 34

# === Worked Example Constants: f(x) = x^2 - 4x + 3 ===
WORKED_TABLE = [
    (-1, 8),
    (0, 3),
    (1, 0),
    (2, -1),
    (3, 0),
    (4, 3),
    (5, 8),
]
ROOTS = [1, 3]
Y_INTERCEPT = (0, 3)
VERTEX = (2, -1)
SYMMETRY_X = 2


def worked_func(x: float) -> float:
    """Evaluate the worked-example quadratic f(x) = x^2 - 4x + 3."""
    return x ** 2 - 4 * x + 3


# === Audio & TTS Settings ===
TTS_ENGINE = "macOS `say` (Daniel, en_GB)"
TTS_VOICE = "Daniel"
TTS_RATE = 155
SAMPLE_RATE = 44100
MUSIC_VOLUME_DB = -25.0

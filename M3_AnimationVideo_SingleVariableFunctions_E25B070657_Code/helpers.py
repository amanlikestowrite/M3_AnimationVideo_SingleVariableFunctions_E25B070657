"""
helpers.py — Reusable visual builders, colour-coded text helpers, and audio-sync utilities.

Keeping these builders separate from the 6 scene files makes each scene
focused, readable, and easy to explain during an oral viva.
"""

import json
from typing import List, Tuple
from manim import (
    Axes,
    BLUE,
    DOWN,
    LEFT,
    RIGHT,
    RoundedRectangle,
    Arrow,
    Text,
    UP,
    VGroup,
    config as manim_config,
)

from config import (
    BG_COLOR,
    BODY_SIZE,
    COLOR_GRAPH,
    COLOR_HIGHLIGHT,
    COLOR_INPUT,
    COLOR_OUTPUT,
    FONT_FAMILY,
    MATH_SIZE,
    PANEL_BG,
    PANEL_BORDER,
    SMALL_SIZE,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TIMINGS_FILE,
    TITLE_SIZE,
)


def apply_scene_defaults() -> None:
    """Apply consistent background colour to the active Manim scene."""
    manim_config.background_color = BG_COLOR


def make_text(
    content: str,
    font_size: int = BODY_SIZE,
    color: str = TEXT_PRIMARY,
    weight: str = "NORMAL",
) -> Text:
    """Create a clean sans-serif Text mobject (used instead of LaTeX)."""
    return Text(content, font=FONT_FAMILY, font_size=font_size, color=color, weight=weight)


def make_scene_header(scene_label: str, title: str) -> VGroup:
    """Build a consistent top-left scene header with a coloured tag and title."""
    tag = make_text(scene_label.upper(), font_size=16, color=COLOR_INPUT, weight="BOLD")
    heading = make_text(title, font_size=TITLE_SIZE - 4, color=TEXT_PRIMARY, weight="BOLD")
    group = VGroup(tag, heading).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    group.to_corner(UP + LEFT, buff=0.45)
    return group


def make_math_text(content: str, font_size: int = MATH_SIZE, color: str = TEXT_PRIMARY) -> Text:
    """Create a readable Unicode-math Text mobject."""
    return Text(content, font=FONT_FAMILY, font_size=font_size, color=color)


def fit_to_frame(mobject, max_width: float = 12.8, max_height: float = 6.6):
    """Scale a mobject down only if it exceeds the safe 16:9 frame bounds."""
    if mobject.width > max_width:
        mobject.scale_to_fit_width(max_width)
    if mobject.height > max_height:
        mobject.scale_to_fit_height(max_height)
    return mobject


def build_function_machine(rule_label: str = "f(x) = x² − 4x + 3") -> VGroup:
    """
    Build a visual 'function machine' diagram:
    [ input arrow ] -> [ rounded box with rule ] -> [ output arrow ]
    """
    box = RoundedRectangle(
        corner_radius=0.22,
        width=4.4,
        height=2.1,
        fill_color=PANEL_BG,
        fill_opacity=0.95,
        stroke_color=COLOR_GRAPH,
        stroke_width=3,
    )
    machine_title = make_text("FUNCTION MACHINE", font_size=16, color=TEXT_MUTED, weight="BOLD")
    rule = make_math_text(rule_label, font_size=28, color=COLOR_GRAPH)
    inner = VGroup(machine_title, rule).arrange(DOWN, buff=0.22).move_to(box.get_center())

    in_arrow = Arrow(
        start=box.get_left() + LEFT * 1.8,
        end=box.get_left() + LEFT * 0.08,
        color=COLOR_INPUT,
        stroke_width=5,
        buff=0,
    )
    out_arrow = Arrow(
        start=box.get_right() + RIGHT * 0.08,
        end=box.get_right() + RIGHT * 1.8,
        color=COLOR_OUTPUT,
        stroke_width=5,
        buff=0,
    )
    in_tag = make_text("Input x", font_size=20, color=COLOR_INPUT, weight="BOLD").next_to(in_arrow, UP, buff=0.14)
    out_tag = make_text("Output f(x)", font_size=20, color=COLOR_OUTPUT, weight="BOLD").next_to(out_arrow, UP, buff=0.14)

    return VGroup(box, inner, in_arrow, out_arrow, in_tag, out_tag)


def build_coordinate_axes(
    x_range: Tuple[float, float, float] = (-2, 6, 1),
    y_range: Tuple[float, float, float] = (-2, 9, 1),
    x_length: float = 7.4,
    y_length: float = 5.4,
) -> Tuple[Axes, VGroup]:
    """
    Build labelled 2D coordinate axes with colour-coded axis names:
    x in blue, f(x) in orange.
    """
    axes = Axes(
        x_range=list(x_range),
        y_range=list(y_range),
        x_length=x_length,
        y_length=y_length,
        axis_config={
            "color": TEXT_MUTED,
            "include_numbers": True,
            "label_constructor": Text,
            "font_size": 20,
            "decimal_number_config": {"num_decimal_places": 0, "color": TEXT_MUTED},
        },
        tips=True,
    )
    x_lbl = make_math_text("x", font_size=24, color=COLOR_INPUT).next_to(axes.x_axis.get_end(), RIGHT, buff=0.15)
    y_lbl = make_math_text("f(x)", font_size=24, color=COLOR_OUTPUT).next_to(axes.y_axis.get_end(), UP, buff=0.12)
    labels = VGroup(x_lbl, y_lbl)
    return axes, labels


def load_beat_timings(scene_key: str, default_durations: List[Tuple[float, float]]) -> List[Tuple[float, float]]:
    """
    Load (speech_duration, post_pause) pairs for each narration beat from timings.json.
    Falls back to default_durations if timings.json has not been generated yet.
    """
    if not TIMINGS_FILE.exists():
        return default_durations
    try:
        data = json.loads(TIMINGS_FILE.read_text(encoding="utf-8"))
        beats = data.get(scene_key)
        if not beats or len(beats) != len(default_durations):
            return default_durations
        return [(float(b["duration"]), float(b["pause"])) for b in beats]
    except Exception:
        return default_durations


def sync_wait(scene, total_target: float, elapsed: float) -> None:
    """Wait the remaining time in a beat so animation matches narration exactly."""
    remaining = total_target - elapsed
    if remaining > 0.04:
        scene.wait(remaining)

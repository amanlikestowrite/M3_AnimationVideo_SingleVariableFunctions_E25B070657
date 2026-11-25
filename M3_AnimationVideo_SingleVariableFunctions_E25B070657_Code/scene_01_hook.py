"""
scene_01_hook.py — Opening Frame + Scene 1: Hook / Context.

Introduces the student/course metadata, poses the guiding question,
demonstrates the function machine with x = 3 -> 0, and contrasts with
a non-function (circle failing the vertical line test).
"""

from manim import (
    Axes,
    Circle,
    Create,
    DashedLine,
    Dot,
    DOWN,
    FadeIn,
    FadeOut,
    Indicate,
    LEFT,
    RIGHT,
    RoundedRectangle,
    Scene,
    UP,
    VGroup,
    Write,
)

from config import (
    COLOR_ALERT,
    COLOR_GRAPH,
    COLOR_HIGHLIGHT,
    COLOR_INPUT,
    COLOR_OUTPUT,
    CONCEPT_TITLE,
    COURSE_NAME,
    PANEL_BG,
    PANEL_BORDER,
    PROJECT_TITLE,
    STUDENT_ID,
    STUDENT_NAME,
    TEXT_MUTED,
    TEXT_PRIMARY,
)
from helpers import (
    apply_scene_defaults,
    build_function_machine,
    load_beat_timings,
    make_math_text,
    make_scene_header,
    make_text,
    sync_wait,
)


class Scene01Hook(Scene):
    def construct(self) -> None:
        apply_scene_defaults()
        beats = load_beat_timings(
            "scene_01",
            [(4.5, 0.8), (8.0, 0.9), (9.5, 0.9), (9.0, 1.0)],
        )

        # === Beat 1: Opening Frame (Title, Concept, Student Name & ID) ===
        d1, p1 = beats[0]
        course_lbl = make_text(f"{COURSE_NAME}  •  {PROJECT_TITLE}", font_size=19, color=COLOR_INPUT, weight="BOLD")
        title_lbl = make_text(CONCEPT_TITLE, font_size=48, color=TEXT_PRIMARY, weight="BOLD")
        rule_lbl = make_math_text("Worked Example:  f(x) = x² − 4x + 3", font_size=28, color=COLOR_GRAPH)
        student_lbl = make_text(f"{STUDENT_NAME}   |   URN: {STUDENT_ID}", font_size=24, color=TEXT_MUTED)

        opening_card = RoundedRectangle(
            corner_radius=0.25,
            width=11.4,
            height=4.8,
            fill_color=PANEL_BG,
            fill_opacity=0.9,
            stroke_color=COLOR_INPUT,
            stroke_width=2.5,
        )
        opening_content = VGroup(course_lbl, title_lbl, rule_lbl, student_lbl).arrange(DOWN, buff=0.38)
        opening_content.move_to(opening_card.get_center())
        opening_group = VGroup(opening_card, opening_content)

        self.play(FadeIn(opening_group, shift=UP * 0.2), run_time=1.0)
        sync_wait(self, d1 + p1, 1.8)
        self.play(FadeOut(opening_group), run_time=0.8)

        # === Beat 2: Guiding Question ===
        d2, p2 = beats[1]
        header = make_scene_header("Scene 1 • Hook & Context", "One Rule, Many Numbers")
        q_line1 = make_text("How can one rule turn every number into", font_size=34, color=TEXT_PRIMARY)
        q_line2 = make_text("exactly one other number,", font_size=34, color=COLOR_HIGHLIGHT, weight="BOLD")
        q_line3 = make_text("and how can we SEE that rule all at once?", font_size=34, color=COLOR_GRAPH, weight="BOLD")
        question = VGroup(q_line1, q_line2, q_line3).arrange(DOWN, buff=0.28).move_to([0, -0.2, 0])

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.7)
        self.play(Write(q_line1), run_time=1.4)
        self.play(Write(q_line2), run_time=1.2)
        self.play(Write(q_line3), run_time=1.4)
        sync_wait(self, d2 + p2, 4.7)

        # === Beat 3: Function Machine (x = 3 -> 0) ===
        d3, p3 = beats[2]
        self.play(FadeOut(question), run_time=0.6)

        machine = build_function_machine("f(x) = x² − 4x + 3").move_to([0, 0.2, 0])
        self.play(Create(machine), run_time=1.4)

        in_val = make_math_text("x = 3", font_size=28, color=COLOR_INPUT)
        in_val.next_to(machine[2], LEFT, buff=0.25)
        eval_text = make_math_text("3² − 4(3) + 3 = 0", font_size=26, color=TEXT_PRIMARY).next_to(machine, DOWN, buff=0.45)
        out_val = make_math_text("f(3) = 0", font_size=28, color=COLOR_OUTPUT)
        out_val.next_to(machine[3], RIGHT, buff=0.25)

        self.play(FadeIn(in_val, shift=RIGHT * 0.25), run_time=0.8)
        self.play(Indicate(in_val, color=COLOR_INPUT), run_time=0.9)
        self.play(Indicate(machine[0], color=COLOR_GRAPH), Write(eval_text), run_time=1.4)
        self.play(FadeIn(out_val, shift=RIGHT * 0.3), run_time=0.9)
        sync_wait(self, d3 + p3, 6.0)

        # === Beat 4: Contrast with a Non-Function (Circle failing vertical line test) ===
        d4, p4 = beats[3]
        self.play(FadeOut(VGroup(machine, in_val, eval_text, out_val)), run_time=0.6)

        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=4.6,
            y_length=4.6,
            axis_config={"color": TEXT_MUTED, "include_numbers": False},
        ).move_to([-2.4, -0.35, 0])

        circle = Circle(radius=axes.x_axis.unit_size * 3, color=COLOR_ALERT, stroke_width=4)
        circle.move_to(axes.c2p(0, 0))
        vline = DashedLine(
            start=axes.c2p(1, -3.6),
            end=axes.c2p(1, 3.6),
            color=COLOR_INPUT,
            stroke_width=3,
        )
        y_hit = (9 - 1) ** 0.5
        dot_top = Dot(axes.c2p(1, y_hit), color=COLOR_ALERT, radius=0.09)
        dot_bot = Dot(axes.c2p(1, -y_hit), color=COLOR_ALERT, radius=0.09)

        note_box = RoundedRectangle(
            corner_radius=0.18,
            width=5.6,
            height=3.0,
            fill_color=PANEL_BG,
            fill_opacity=0.95,
            stroke_color=COLOR_ALERT,
            stroke_width=2.5,
        ).move_to([3.2, -0.35, 0])
        n1 = make_text("NOT a Function", font_size=28, color=COLOR_ALERT, weight="BOLD")
        n2 = make_math_text("Circle: x² + y² = 9", font_size=24, color=TEXT_PRIMARY)
        n3 = make_text("Input x = 1 hits TWO outputs", font_size=22, color=COLOR_INPUT)
        n4 = make_text("Fails the Vertical Line Test", font_size=22, color=TEXT_MUTED)
        note_content = VGroup(n1, n2, n3, n4).arrange(DOWN, buff=0.22).move_to(note_box.get_center())

        self.play(Create(axes), Create(circle), FadeIn(note_box), Write(n1), Write(n2), run_time=1.8)
        self.play(Create(vline), FadeIn(dot_top), FadeIn(dot_bot), Write(n3), Write(n4), run_time=1.8)
        sync_wait(self, d4 + p4, 4.2)
        self.play(FadeOut(VGroup(header, axes, circle, vline, dot_top, dot_bot, note_box, note_content)), run_time=0.6)
